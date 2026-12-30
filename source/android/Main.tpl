package org.gassf.pcs;
import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.*;
import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;

/** Shows the study app, which is packed inside this APK, and gets newer lessons when online. Nothing about the student is sent. */
public class Main extends Activity {
  static final String HOST = "pcs.app.invalid";
  WebView w;
  long last;
  boolean busy;
  final Phone phone = new Phone(this);
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    w = new WebView(this);
    w.setBackgroundColor(0xffffffff);
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setAllowFileAccess(false);
    s.setAllowContentAccess(false);
    s.setTextZoom(100);
    w.addJavascriptInterface(phone, "Phone"); // this WebView only ever opens the app's own page
    w.setWebChromeClient(new WebChromeClient());
    w.setWebViewClient(new WebViewClient() {
      @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
        Uri u = r.getUrl();
        if (!HOST.equals(u.getHost())) return null;
        String p = u.getPath();
        if (p == null || p.equals("/") || p.equals("/index.html")) {
          try { return new WebResourceResponse("text/html", "utf-8", page()); } catch (IOException e) { }
        }
        return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", null, new ByteArrayInputStream(new byte[0]));
      }
      @SuppressWarnings("deprecation")
      @Override public boolean shouldOverrideUrlLoading(WebView v, String url) {
        Uri u = Uri.parse(url);
        if (HOST.equals(u.getHost())) return false;
        try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) { }
        return true;
      }
    });
    setContentView(w);
    if (b == null || w.restoreState(b) == null) w.loadUrl("https://" + HOST + "/");
  }
  /** The packed page has version BUILT; a downloaded one is used only when it is newer. */
  static final int BUILT = @V@;
  File file() { return new File(getFilesDir(), "index.html"); }
  int have() { return file().exists() ? Math.max(BUILT, getSharedPreferences("app", 0).getInt("v", 0)) : BUILT; }
  InputStream page() throws IOException {
    if (have() > BUILT) try { return new FileInputStream(file()); } catch (IOException e) { }
    return getAssets().open("index.html");
  }
  @Override protected void onResume() {
    super.onResume();
    long now = android.os.SystemClock.elapsedRealtime();
    if (busy || last != 0 && now - last < 15 * 60000) return;
    last = now; busy = true;
    new Thread(new Runnable() { @Override public void run() {
      final int n = Updater.run(Updater.BASES, have(), file());
      if (n > 0) getSharedPreferences("app", 0).edit().putInt("v", n).commit();
      runOnUiThread(new Runnable() { @Override public void run() {
        busy = false;
        if (n == 0 || isFinishing() || isDestroyed()) return;
        // Never disturb a running test or typing: the new page then opens next time.
        w.evaluateJavascript("(function(){if(location.hash==='#test'||/^(INPUT|TEXTAREA)$/.test((document.activeElement||{}).tagName||''))return 0;location.reload();return 1})()", null);
        android.widget.Toast.makeText(Main.this, "New lessons added", android.widget.Toast.LENGTH_LONG).show();
      } });
    } }).start();
  }
  @Override protected void onSaveInstanceState(Bundle b) { super.onSaveInstanceState(b); w.saveState(b); }
  @Override public void onBackPressed() { if (w.canGoBack()) w.goBack(); else super.onBackPressed(); }
  @Override protected void onDestroy() { phone.close(); w.destroy(); super.onDestroy(); }
}
