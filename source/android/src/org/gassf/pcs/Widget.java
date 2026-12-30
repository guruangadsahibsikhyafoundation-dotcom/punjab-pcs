package org.gassf.pcs;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.widget.RemoteViews;
import org.json.JSONObject;

/** The home-screen widget: days to the exam, lessons done, next lesson. */
public class Widget extends AppWidgetProvider {
  static final long DAY = 86400000L;
  static long day(long t) { return (t + java.util.TimeZone.getDefault().getOffset(t)) / DAY; }
  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { show(c, m, ids); }
  static void refresh(Context c) {
    AppWidgetManager m = AppWidgetManager.getInstance(c);
    if (m == null) return;
    int[] ids = m.getAppWidgetIds(new ComponentName(c, Widget.class));
    if (ids != null && ids.length > 0) show(c, m, ids);
  }
  static void show(Context c, AppWidgetManager m, int[] ids) {
    String num = "PCS", a = "Punjab PCS", b = "Open the app once", d = "";
    try {
      JSONObject o = new JSONObject(c.getSharedPreferences("app", 0).getString("widget", ""));
      long exam = o.optLong("exam"), left = day(exam) - day(System.currentTimeMillis());
      String done = o.optInt("done") + " of " + o.optInt("all") + " lessons done";
      d = "Next: " + o.optString("next");
      if (exam > 0 && left >= 0) { num = String.valueOf(left); a = left == 1 ? "day to the exam" : "days to the exam"; b = done; }
      else { num = String.valueOf(o.optInt("done")); a = "of " + o.optInt("all") + " lessons done"; b = "Set your exam date in the app"; }
    } catch (Exception e) { /* nothing saved yet */ }
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.w);
    v.setTextViewText(R.id.num, num); v.setTextViewText(R.id.a, a); v.setTextViewText(R.id.b, b); v.setTextViewText(R.id.c, d);
    v.setOnClickPendingIntent(R.id.root, PendingIntent.getActivity(c, 0, new Intent(c, Main.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    for (int id : ids) m.updateAppWidget(id, v);
  }
}
