package com.zyph.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.res.Configuration;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.HapticFeedbackConstants;
import android.view.View;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/**
 * Zyph hosts the offline UI (assets/index.html) in a WebView.
 * Everything runs on the device: there is no INTERNET permission.
 */
public class MainActivity extends Activity {

    private static final int REQ_SAVE = 4101;

    private WebView web;
    private String pendingText;

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        web = new WebView(this);
        web.setBackgroundColor(isNight() ? 0xFF2B0711 : 0xFFFBF5F6);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        s.setDisplayZoomControls(false);
        s.setTextZoom(100);
        s.setAllowContentAccess(false);

        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                // Never navigate away from the bundled page.
                return !request.getUrl().toString().startsWith("file:///android_asset/");
            }
        });
        web.addJavascriptInterface(new Bridge(), "Android");

        if (savedInstanceState == null) {
            web.loadUrl("file:///android_asset/index.html");
        } else {
            web.restoreState(savedInstanceState);
        }
    }

    @Override
    public void onConfigurationChanged(Configuration newConfig) {
        super.onConfigurationChanged(newConfig);
        if (web != null) {
            web.evaluateJavascript("window.__zyphSystemChanged&&window.__zyphSystemChanged()", null);
        }
    }

    /** Let the page close a dialog or leave a tab before the app exits. */
    @Override
    public void onBackPressed() {
        if (web == null) {
            super.onBackPressed();
            return;
        }
        web.evaluateJavascript("(window.__zyphBack&&window.__zyphBack())?'1':'0'", value -> {
            if (value == null || !value.contains("1")) {
                super.onBackPressed();
            }
        });
    }

    /** Result of the "Save as TXT" file picker. No storage permission is needed. */
    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode != REQ_SAVE) return;
        String text = pendingText;
        pendingText = null;
        if (resultCode != RESULT_OK || data == null || data.getData() == null) {
            notifySaved("cancel");
            return;
        }
        if (text == null) {
            notifySaved("fail");
            return;
        }
        boolean ok = false;
        try (OutputStream os = getContentResolver().openOutputStream(data.getData(), "wt")) {
            if (os != null) {
                os.write(text.getBytes(StandardCharsets.UTF_8));
                os.flush();
                ok = true;
            }
        } catch (Exception ignored) {
        }
        notifySaved(ok ? "ok" : "fail");
    }

    private void notifySaved(String state) {
        if (web != null) {
            web.evaluateJavascript("window.__zyphSaved&&window.__zyphSaved('" + state + "')", null);
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        super.onSaveInstanceState(outState);
        if (web != null) web.saveState(outState);
    }

    @Override
    protected void onDestroy() {
        if (web != null) {
            web.removeJavascriptInterface("Android");
            web.destroy();
            web = null;
        }
        super.onDestroy();
    }

    private boolean isNight() {
        int m = getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK;
        return m == Configuration.UI_MODE_NIGHT_YES;
    }

    /** Methods callable from the page as window.Android.* */
    private class Bridge {

        @JavascriptInterface
        public boolean isNight() {
            return MainActivity.this.isNight();
        }

        @JavascriptInterface
        public void copy(final String text) {
            runOnUiThread(() -> {
                ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                if (cm != null) cm.setPrimaryClip(ClipData.newPlainText("Zyph", text == null ? "" : text));
            });
        }

        @JavascriptInterface
        public String paste() {
            try {
                ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                if (cm != null && cm.hasPrimaryClip()) {
                    ClipData d = cm.getPrimaryClip();
                    if (d != null && d.getItemCount() > 0) {
                        CharSequence c = d.getItemAt(0).coerceToText(MainActivity.this);
                        return c == null ? "" : c.toString();
                    }
                }
            } catch (Exception ignored) {
            }
            return "";
        }

        @JavascriptInterface
        public void share(final String text) {
            runOnUiThread(() -> {
                Intent i = new Intent(Intent.ACTION_SEND);
                i.setType("text/plain");
                i.putExtra(Intent.EXTRA_TEXT, text == null ? "" : text);
                startActivity(Intent.createChooser(i, "Share"));
            });
        }

        @JavascriptInterface
        public void open(final String url) {
            if (url == null || !url.startsWith("https://")) return;
            runOnUiThread(() -> {
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
                } catch (ActivityNotFoundException ignored) {
                }
            });
        }

        @JavascriptInterface
        public void saveText(final String name, final String text) {
            runOnUiThread(() -> {
                pendingText = text == null ? "" : text;
                try {
                    Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                    i.addCategory(Intent.CATEGORY_OPENABLE);
                    i.setType("text/plain");
                    i.putExtra(Intent.EXTRA_TITLE, name == null || name.isEmpty() ? "zyph.txt" : name);
                    startActivityForResult(i, REQ_SAVE);
                } catch (ActivityNotFoundException e) {
                    pendingText = null;
                    notifySaved("fail");
                }
            });
        }

        @JavascriptInterface
        public void haptic() {
            runOnUiThread(() -> {
                if (web != null) web.performHapticFeedback(HapticFeedbackConstants.VIRTUAL_KEY);
            });
        }

        @SuppressWarnings("deprecation")
        @JavascriptInterface
        public void setTheme(final boolean dark, final String bg, final String nav) {
            runOnUiThread(() -> {
                try {
                    int bgc = Color.parseColor(bg);
                    int navc = Color.parseColor(nav);
                    if (web != null) web.setBackgroundColor(bgc);
                    getWindow().setStatusBarColor(bgc);
                    getWindow().setNavigationBarColor(navc);
                    View decor = getWindow().getDecorView();
                    int f = decor.getSystemUiVisibility();
                    if (Build.VERSION.SDK_INT >= 23) {
                        f = dark ? (f & ~View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR) : (f | View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR);
                    }
                    if (Build.VERSION.SDK_INT >= 26) {
                        f = dark ? (f & ~View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR) : (f | View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
                    }
                    decor.setSystemUiVisibility(f);
                } catch (Exception ignored) {
                }
            });
        }
    }
}
