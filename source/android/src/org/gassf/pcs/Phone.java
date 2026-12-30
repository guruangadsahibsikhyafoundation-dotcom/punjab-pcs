package org.gassf.pcs;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.webkit.JavascriptInterface;
import java.util.Locale;
import org.json.JSONArray;

/** What the lesson page can ask the phone to do: read aloud, and fill the home-screen widget. */
class Phone {
  final Main m;
  TextToSpeech t;
  boolean ready;
  String wait;
  Phone(Main m) { this.m = m; }
  @JavascriptInterface public void speak(final String json) {
    m.runOnUiThread(new Runnable() { @Override public void run() {
      try {
        if (t != null && ready) { say(json); return; }
        wait = json;
        if (t != null) return;
        t = new TextToSpeech(m.getApplicationContext(), new TextToSpeech.OnInitListener() { @Override public void onInit(final int s) {
          m.runOnUiThread(new Runnable() { @Override public void run() {
            ready = s == TextToSpeech.SUCCESS;
            if (ready && wait != null) say(wait); else if (!ready) { t = null; fail(); }
            wait = null;
          } });
        } });
      } catch (Exception e) { fail(); }
    } });
  }
  void say(String json) {
    try {
      JSONArray a = new JSONArray(json);
      t.stop();
      t.setOnUtteranceProgressListener(new UtteranceProgressListener() {
        @Override public void onStart(String id) { }
        @Override public void onError(String id) { onDone(id); }
        @Override public void onDone(String id) { if ("end".equals(id)) done(); }
      });
      Locale pa = new Locale("pa", "IN"), en = new Locale("en", "IN");
      boolean hasPa = t.isLanguageAvailable(pa) >= 0;
      if (t.isLanguageAvailable(en) < 0) en = Locale.US;
      t.setSpeechRate(.95f);
      for (int i = 0; i < a.length(); i++) {
        String x = a.getString(i);
        boolean g = false;
        for (int k = 0; k < x.length(); k++) if (x.charAt(k) >= 0x0a00 && x.charAt(k) <= 0x0a7f) { g = true; break; }
        if (x.length() > 3900) x = x.substring(0, 3900);
        t.setLanguage(g && hasPa ? pa : en);
        t.speak(x, TextToSpeech.QUEUE_ADD, null, i == a.length() - 1 ? "end" : "p" + i);
      }
    } catch (Exception e) { fail(); }
  }
  void done() { m.runOnUiThread(new Runnable() { @Override public void run() { try { m.w.evaluateJavascript("dispatchEvent(new Event('saydone'))", null); } catch (Exception e) { } } }); }
  void fail() { android.widget.Toast.makeText(m, "This phone has no reading voice. Add one in Settings: Text-to-speech.", android.widget.Toast.LENGTH_LONG).show(); done(); }
  @JavascriptInterface public void stop() { m.runOnUiThread(new Runnable() { @Override public void run() { wait = null; try { if (t != null) t.stop(); } catch (Exception e) { } } }); }
  @JavascriptInterface public void widget(final String json) {
    if (json == null || json.length() > 4000) return;
    m.runOnUiThread(new Runnable() { @Override public void run() {
      try { m.getSharedPreferences("app", 0).edit().putString("widget", json).apply(); Widget.refresh(m); } catch (Exception e) { }
    } });
  }
  void close() { try { if (t != null) t.shutdown(); } catch (Exception e) { } t = null; }
}
