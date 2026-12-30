set -e; cd /home/claude/apk; unset JAVA_TOOL_OPTIONS; A=/usr/lib/android-sdk/platforms/android-23/android.jar
sed -i -E "s/versionCode=\"[0-9]+\" android:versionName=\"[^\"]+\"/versionCode=\"$1\" android:versionName=\"1.$1\"/" AndroidManifest.xml
rm -rf obj classes.dex u.apk a.apk; mkdir obj
mkdir -p gen; aapt package -f -m -J gen -M AndroidManifest.xml -S res -I $A
javac -nowarn -source 8 -target 8 -bootclasspath $A -d obj src/org/gassf/pcs/*.java gen/org/gassf/pcs/R.java 2>&1 | grep -E 'error|\.java:' || true
dalvik-exchange --dex --min-sdk-version=23 --output=classes.dex obj 2>/dev/null
aapt package -f -M AndroidManifest.xml -S res -A assets -I $A -0 arsc -F u.apk; aapt add -k u.apk classes.dex >/dev/null; zipalign -f -p 4 u.apk a.apk
apksigner sign --ks key.p12 --ks-pass pass:$KEYPASS --min-sdk-version 23 --out ../out/Punjab-PCS.apk a.apk 2>/dev/null; apksigner verify ../out/Punjab-PCS.apk 2>/dev/null; aapt dump badging ../out/Punjab-PCS.apk | head -1; ls -l classes.dex
