![Minecraft Plugin Studio](assets/studio.svg)

[English](../README.md)

# راهنمای فارسی Minecraft Plugin Studio

با این اسکیل می‌توانی برای **Bukkit، Spigot، Paper، Purpur و Folia** پلاگین جاوا بسازی، پلاگین قدیمی را به نسخه‌های جدید منتقل کنی یا سازگاری فایل JAR را بررسی کنی.

## نصب سریع

اگر قبلاً اسکیل را در Codex به‌صورت سراسری نصب کرده‌ای، لازم نیست دوباره نصبش کنی. برای نصب در پروژه‌ای دیگر، ابتدا مخزن را در کنار پوشهٔ پروژه دریافت کن.

```sh
git clone https://github.com/realmmk1386/minecraft-plugin-skills.git
cd minecraft-plugin-skills
```

با پایتون ۳٫۹ یا جدیدتر، یکی از دستورهای زیر را اجرا کن. مسیر نمونه را با مسیر پوشهٔ موجود پروژهٔ خودت جایگزین کن.

| ابزار | دستور نصب |
| --- | --- |
| Codex | `python tools/skills.py install codex --project "../MyPlugin"` |
| Claude Code | `python tools/skills.py install claude --project "../MyPlugin"` |
| Antigravity | `python tools/skills.py install antigravity --project "../MyPlugin"` |

مسیر پروژه برای Codex و Antigravity مشترک است و یک بار نصب برای هر دو کافی است. نصب‌کننده روی پوشهٔ موجود نمی‌نویسد. بعد از نصب، یک نشست جدید در پروژه باز کن.

## نصب دستی و سراسری

[پوشهٔ کامل اسکیل](../skills/minecraft-plugin-multiversion) را همراه اسکریپت‌ها و راهنماهایش در مسیر مناسب کپی کن.

| ابزار | مسیر پروژه | مسیر سراسری کاربر |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |

## نمونه درخواست

در Codex از `$minecraft-plugin-multiversion` و در Claude Code از `/minecraft-plugin-multiversion` استفاده کن. در Antigravity اسکیل را از منوی اسلش انتخاب کن.

> یک پلاگین خانه برای Spigot 1.16.5 و Paper 26.4 بساز. اگر ممکن است یک JAR مشترک بده. نتیجهٔ کامپایل و تست روی سرور را جدا گزارش کن.

> دستور تلپورت تأخیری من را برای Folia بررسی کن. اگر بازیکن وسط شمارش معکوس منطقه عوض کرد یا از بازی خارج شد، عملیات را درست مدیریت کن.

## محدودهٔ سازگاری

فهرست نسخه‌ها شامل ۱۰۴ انتشار رسمی از 1.0 تا 26.4 است. برای هر نسخه باید وجود بیلد سرور و API مناسب بررسی شود. نمونهٔ راهنما با API دو نسخهٔ 1.16.5 و 26.4 اسپایگات کامپایل شده است. اجرای همهٔ ترکیب‌ها روی سرور واقعی تأیید نشده است.

[راهنمای فنی پلتفرم‌ها](../skills/minecraft-plugin-multiversion/references/platforms.md) · [روش نصب به‌صورت پلاگین](../README.md#install)
