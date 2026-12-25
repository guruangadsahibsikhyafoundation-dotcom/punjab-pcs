package org.gassf.pcs;
import java.io.*;
import java.net.*;
import java.security.MessageDigest;
import java.util.regex.*;

/** Gets a newer copy of the app page. A copy is used only when it is complete (its SHA-256 matches). */
class Updater {
  static final String REPO = "guruangadsahibsikhyafoundation-dotcom/punjab-pcs";
  static final String[] BASES = {
    "https://raw.githubusercontent.com/" + REPO + "/main/",
    "https://guruangadsahibsikhyafoundation-dotcom.github.io/punjab-pcs/",
    "https://cdn.jsdelivr.net/gh/" + REPO + "@main/" };

  /** Returns the new version number after writing it to out, or 0 when there is nothing newer. */
  static int run(String[] bases, int have, File out) {
    for (String b : bases) {
      try {
        String info = new String(get(b + "version.json?t=" + System.currentTimeMillis(), 4096), "UTF-8");
        Matcher v = Pattern.compile("\"v\"\\s*:\\s*(\\d{1,9})").matcher(info), h = Pattern.compile("\"sha256\"\\s*:\\s*\"([0-9a-f]{64})\"").matcher(info);
        if (!v.find() || !h.find()) continue;
        int n = Integer.parseInt(v.group(1));
        if (n <= have) return 0;
        byte[] d = get(b + "index.html?v=" + n, 12000000);
        StringBuilder s = new StringBuilder();
        for (byte x : MessageDigest.getInstance("SHA-256").digest(d)) s.append(String.format("%02x", x & 255));
        if (!s.toString().equals(h.group(1))) continue;
        File t = new File(out.getPath() + ".tmp");
        FileOutputStream f = new FileOutputStream(t);
        try { f.write(d); f.getFD().sync(); } finally { f.close(); }
        if (t.renameTo(out)) return n;
      } catch (Exception e) { /* try the next place */ }
    }
    return 0;
  }
  static byte[] get(String url, int max) throws IOException {
    HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
    c.setConnectTimeout(12000); c.setReadTimeout(25000); c.setUseCaches(false);
    try {
      if (c.getResponseCode() != 200) throw new IOException("HTTP " + c.getResponseCode());
      InputStream i = c.getInputStream(); ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[16384];
      for (int n; (n = i.read(b)) > 0; ) { o.write(b, 0, n); if (o.size() > max) throw new IOException("too big"); }
      return o.toByteArray();
    } finally { c.disconnect(); }
  }
}
