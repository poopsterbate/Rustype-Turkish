# Rustype Türkçe

[English](#english) · [简体中文](#简体中文) · [Rustype](https://github.com/poopsterbate/Rustype)

Rustype 1.4 veya üstü için isteğe bağlı bir dil paketidir. Windows ve macOS üzerinde Çince ve İngilizce ile birlikte çalışır.

1. Rustype ayarlarında **Language packs** bölümünü açın. Aşağıdaki GitHub bağlantısını girin.
2. **Add from GitHub** düğmesine basın. Paket adını ve adresi kontrol edip yüklemeyi onaylayın.
3. Türkçe arayüz için **Appearance → Language → Türkçe** seçin. Türkçe önerileri **Yazma** sekmesinden açıp kapatabilirsiniz.

```text
https://github.com/poopsterbate/Rustype-Turkish
```

Windows’ta Shift, Mac’te Caps Lock ile Latin harflerine geçin. `tesekkurler` yazın, **teşekkürler** önerisini Tab ile kabul edin. `merhaba` ve 你好 ile çift yönlü sözlüğü deneyin.

## English

A standalone, data-only language pack for Rustype 1.4 or later. Paste the repository URL above in **Settings → Language packs**, choose **Add from GitHub**, review the publisher and confirm. Reopen Settings if it was already open in another session.

- 15,027 unique words for suggestions, accent restoration and spelling help, plus 275 Chinese dictionary entries.
- Optional Turkish Settings labels. Choose **Appearance → Language → Türkçe**. System installation and administrative prompts use built-in languages.
- In Latin mode, try `Turkce` → Türkçe or `merhba` → merhaba. English remains available.
- Toggle in **Typing** or remove in **Language packs**. To update, remove and add again. Reopen a running editor if it has cached an earlier version of this pack.

The download contains text only. Input stays on the device. GitHub receives the download request. The pack does not install a keyboard or a background service.

## 简体中文

适用于 Rustype 1.4 及以上版本。将上面的仓库网址粘贴到「设置 → 语言包」，选择「从 GitHub 添加」，核对来源并确认。可在「外观 → 界面语言」选择土耳其语，在「输入」中单独开关建议。中文和英文可继续使用。支持重音补全、拼写建议及 275 条双向词义。更新时先移除再添加。如编辑器仍在使用旧词库，请重新打开编辑器。

## Build and licensing

Run `python build.py` with Python 3.10 or newer to generate `Rustype.rtlang`. Keep the filename when attaching it to a stable GitHub release. The original code, mappings and translations are [GPLv3](LICENSE). The derived frequency list retains [CC BY-SA 4.0](CC-BY-SA-4.0.txt). See [provenance and changes](NOTICE.md).
