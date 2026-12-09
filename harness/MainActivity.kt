package com.pdc.cutsweep

import android.content.Context
import android.os.Build
import android.os.Bundle
import android.os.Looper
import android.os.SystemClock
import android.util.Log
import android.util.Printer
import android.view.WindowManager
import android.webkit.JavascriptInterface
import android.webkit.WebView
import androidx.activity.enableEdgeToEdge
import org.json.JSONObject
import java.io.File
import java.util.concurrent.atomic.AtomicLong

class MainActivity : TauriActivity() {
  override fun onCreate(savedInstanceState: Bundle?) {
    enableEdgeToEdge()
    if (Build.VERSION.SDK_INT >= 27) {
      setShowWhenLocked(true)
      setTurnScreenOn(true)
    }
    window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
    super.onCreate(savedInstanceState)
  }

  override fun onWebViewCreate(webView: WebView) {
    webView.addJavascriptInterface(CutBench(applicationContext, intent.extras), "CutBench")
  }
}

/** Bench bridge: configuration, file log and Android main-thread monitor. */
class CutBench(private val context: Context, private val extras: Bundle?) {
  private val out = File(context.filesDir, "cutsweep.log")
  private val maxNs = AtomicLong(0)
  private var started = 0L
  // Measures the longest message dispatched by the main Looper between uiReset() and uiMaxUs().
  private val printer = Printer { line ->
    if (line.startsWith(">>>>>")) {
      started = SystemClock.elapsedRealtimeNanos()
    } else if (line.startsWith("<<<<<") && started != 0L) {
      val spent = SystemClock.elapsedRealtimeNanos() - started
      started = 0L
      while (true) {
        val previous = maxNs.get()
        if (spent <= previous || maxNs.compareAndSet(previous, spent)) break
      }
    }
  }

  init {
    out.delete()
  }

  @JavascriptInterface
  fun config(): String {
    val json = JSONObject()
    extras?.keySet()?.forEach { key -> json.put(key, extras.get(key)?.toString()) }
    json.put("sdk", Build.VERSION.SDK_INT)
    json.put("model", Build.MODEL)
    json.put("webview", if (Build.VERSION.SDK_INT >= 26) WebView.getCurrentWebViewPackage()?.let { it.packageName + " " + it.versionName } else "")
    return json.toString()
  }

  @JavascriptInterface
  @Synchronized
  fun log(message: String) {
    out.appendText(message + "\n")
    Log.i("CutBench", if (message.length > 300) message.substring(0, 300) + "…" else message)
  }

  @JavascriptInterface
  fun uiMonitor(on: Boolean) {
    Looper.getMainLooper().setMessageLogging(if (on) printer else null)
  }

  @JavascriptInterface
  fun uiReset() {
    maxNs.set(0)
  }

  @JavascriptInterface
  fun uiMaxUs(): Int = (maxNs.get() / 1000).toInt()
}
