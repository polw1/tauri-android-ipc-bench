# Release builds run R8: keep the JavaScript interface used by bench.ts.
-keepclassmembers class com.pdc.cutsweep.CutBench {
  @android.webkit.JavascriptInterface public *;
}
