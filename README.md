Last updated: 2026-12-06

# مكتبة slacker للغة APL

مكتبة slacker للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `slacker`.

## التثبيت

```
عمار مكتبة تحميل slacker
```

أو من داخل مشروعك:

```apl
استورد slacker
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `slacker`، فلازم تكون متسطبة:

```
pip install slacker
```

## الكلمات اللي بتضيفها

**188 عنصراً عربياً** (الدوال: 183، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سلاكير_API` | `slacker.API` | دالة |
| `سلاكير_API_تيست` | `slacker.API.test` | دالة |
| `سلاكير_DND` | `slacker.DND` | دالة |
| `سلاكير_DND_تيم_معلومات` | `slacker.DND.team_info` | دالة |
| `سلاكير_DND_ضبط_سنوز` | `slacker.DND.set_snooze` | دالة |
| `سلاكير_DND_معلومات` | `slacker.DND.info` | دالة |
| `سلاكير_DND_نهاية_دند` | `slacker.DND.end_dnd` | دالة |
| `سلاكير_DND_نهاية_سنوز` | `slacker.DND.end_snooze` | دالة |
| `سلاكير_IDP_جراوبس` | `slacker.IDPGroups` | دالة |
| `سلاكير_IDP_جراوبس_قائمة` | `slacker.IDPGroups.list` | دالة |
| `سلاكير_IM` | `slacker.IM` | دالة |
| `سلاكير_IM_أغلق` | `slacker.IM.close` | دالة |
| `سلاكير_IM_افتح` | `slacker.IM.open` | دالة |
| `سلاكير_IM_ريبليس` | `slacker.IM.replies` | دالة |
| `سلاكير_IM_قائمة` | `slacker.IM.list` | دالة |
| `سلاكير_IM_مارك` | `slacker.IM.mark` | دالة |
| `سلاكير_IM_هيستوري` | `slacker.IM.history` | دالة |
| `سلاكير_MPIM` | `slacker.MPIM` | دالة |
| `سلاكير_MPIM_أغلق` | `slacker.MPIM.close` | دالة |
| `سلاكير_MPIM_افتح` | `slacker.MPIM.open` | دالة |
| `سلاكير_MPIM_ريبليس` | `slacker.MPIM.replies` | دالة |
| `سلاكير_MPIM_قائمة` | `slacker.MPIM.list` | دالة |
| `سلاكير_MPIM_مارك` | `slacker.MPIM.mark` | دالة |
| `سلاكير_MPIM_هيستوري` | `slacker.MPIM.history` | دالة |
| `سلاكير_O_اوث` | `slacker.OAuth` | دالة |
| `سلاكير_O_اوث_اكسيس` | `slacker.OAuth.access` | دالة |
| `سلاكير_O_اوث_توكين` | `slacker.OAuth.token` | دالة |
| `سلاكير_RTM` | `slacker.RTM` | دالة |
| `سلاكير_RTM_بدء` | `slacker.RTM.start` | دالة |
| `سلاكير_RTM_كونيكت` | `slacker.RTM.connect` | دالة |
| `سلاكير_أساس_API` | `slacker.BaseAPI` | دالة |
| `سلاكير_أساس_API_بوست` | `slacker.BaseAPI.post` | دالة |
| `سلاكير_أساس_API_جلب` | `slacker.BaseAPI.get` | دالة |
| `سلاكير_ابس` | `slacker.Apps` | دالة |
| `سلاكير_ابس_بيرميسيونس` | `slacker.AppsPermissions` | دالة |
| `سلاكير_ابس_بيرميسيونس_ريكويست` | `slacker.AppsPermissions.request` | دالة |
| `سلاكير_ابس_بيرميسيونس_معلومات` | `slacker.AppsPermissions.info` | دالة |
| `سلاكير_ابس_ونينستال` | `slacker.Apps.uninstall` | دالة |
| `سلاكير_اوث` | `slacker.Auth` | دالة |
| `سلاكير_اوث_تيست` | `slacker.Auth.test` | دالة |
| `سلاكير_اوث_ريفوك` | `slacker.Auth.revoke` | دالة |
| `سلاكير_بريسينك` | `slacker.Presence` | دالة |
| `سلاكير_بريسينك_ضبط` | `slacker.Presence.set` | دالة |
| `سلاكير_بوتس` | `slacker.Bots` | دالة |
| `سلاكير_بوتس_معلومات` | `slacker.Bots.info` | دالة |
| `سلاكير_بينس` | `slacker.Pins` | دالة |
| `سلاكير_بينس_أضف` | `slacker.Pins.add` | دالة |
| `سلاكير_بينس_احذف` | `slacker.Pins.remove` | دالة |
| `سلاكير_بينس_قائمة` | `slacker.Pins.list` | دالة |
| `سلاكير_تشات` | `slacker.Chat` | دالة |
| `سلاكير_تشات_احذف` | `slacker.Chat.delete` | دالة |
| `سلاكير_تشات_بوست_ميساج` | `slacker.Chat.post_message` | دالة |
| `سلاكير_تشات_بوست_يفيميرال` | `slacker.Chat.post_ephemeral` | دالة |
| `سلاكير_تشات_جلب_بيرمالينك` | `slacker.Chat.get_permalink` | دالة |
| `سلاكير_تشات_حدّث` | `slacker.Chat.update` | دالة |
| `سلاكير_تشات_كوماند` | `slacker.Chat.command` | دالة |
| `سلاكير_تشات_مي_ميساج` | `slacker.Chat.me_message` | دالة |
| `سلاكير_تشات_ونفورل` | `slacker.Chat.unfurl` | دالة |
| `سلاكير_تشانيلس` | `slacker.Channels` | دالة |
| `سلاكير_تشانيلس_إنشاء` | `slacker.Channels.create` | دالة |
| `سلاكير_تشانيلس_اربط` | `slacker.Channels.join` | دالة |
| `سلاكير_تشانيلس_ارتشيف` | `slacker.Channels.archive` | دالة |
| `سلاكير_تشانيلس_جلب_تشانيل_يد` | `slacker.Channels.get_channel_id` | دالة |
| `سلاكير_تشانيلس_ريبليس` | `slacker.Channels.replies` | دالة |
| `سلاكير_تشانيلس_رينام` | `slacker.Channels.rename` | دالة |
| `سلاكير_تشانيلس_ضبط_بوربوس` | `slacker.Channels.set_purpose` | دالة |
| `سلاكير_تشانيلس_ضبط_توبيك` | `slacker.Channels.set_topic` | دالة |
| `سلاكير_تشانيلس_قائمة` | `slacker.Channels.list` | دالة |
| `سلاكير_تشانيلس_كيك` | `slacker.Channels.kick` | دالة |
| `سلاكير_تشانيلس_ليف` | `slacker.Channels.leave` | دالة |
| `سلاكير_تشانيلس_مارك` | `slacker.Channels.mark` | دالة |
| `سلاكير_تشانيلس_معلومات` | `slacker.Channels.info` | دالة |
| `سلاكير_تشانيلس_هيستوري` | `slacker.Channels.history` | دالة |
| `سلاكير_تشانيلس_ونارتشيف` | `slacker.Channels.unarchive` | دالة |
| `سلاكير_تشانيلس_ينفيت` | `slacker.Channels.invite` | دالة |
| `سلاكير_تيم` | `slacker.Team` | دالة |
| `سلاكير_تيم_اكسيس_لوجس` | `slacker.Team.access_logs` | دالة |
| `سلاكير_تيم_بروفيل` | `slacker.TeamProfile` | دالة |
| `سلاكير_تيم_بروفيل_جلب` | `slacker.TeamProfile.get` | دالة |
| `سلاكير_تيم_بيلابل_معلومات` | `slacker.Team.billable_info` | دالة |
| `سلاكير_تيم_معلومات` | `slacker.Team.info` | دالة |
| `سلاكير_تيم_ينتيجراتيون_لوجس` | `slacker.Team.integration_logs` | دالة |
| `سلاكير_جراوبس` | `slacker.Groups` | دالة |
| `سلاكير_جراوبس_أغلق` | `slacker.Groups.close` | دالة |
| `سلاكير_جراوبس_إنشاء` | `slacker.Groups.create` | دالة |
| `سلاكير_جراوبس_إنشاء_تشيلد` | `slacker.Groups.create_child` | دالة |
| `سلاكير_جراوبس_ارتشيف` | `slacker.Groups.archive` | دالة |
| `سلاكير_جراوبس_افتح` | `slacker.Groups.open` | دالة |
| `سلاكير_جراوبس_ريبليس` | `slacker.Groups.replies` | دالة |
| `سلاكير_جراوبس_رينام` | `slacker.Groups.rename` | دالة |
| `سلاكير_جراوبس_ضبط_بوربوس` | `slacker.Groups.set_purpose` | دالة |
| `سلاكير_جراوبس_ضبط_توبيك` | `slacker.Groups.set_topic` | دالة |
| `سلاكير_جراوبس_قائمة` | `slacker.Groups.list` | دالة |
| `سلاكير_جراوبس_كيك` | `slacker.Groups.kick` | دالة |
| `سلاكير_جراوبس_ليف` | `slacker.Groups.leave` | دالة |
| `سلاكير_جراوبس_مارك` | `slacker.Groups.mark` | دالة |
| `سلاكير_جراوبس_معلومات` | `slacker.Groups.info` | دالة |
| `سلاكير_جراوبس_هيستوري` | `slacker.Groups.history` | دالة |
| `سلاكير_جراوبس_ونارتشيف` | `slacker.Groups.unarchive` | دالة |
| `سلاكير_جراوبس_ينفيت` | `slacker.Groups.invite` | دالة |
| `سلاكير_خطأ` | `slacker.Error` | دالة |
| `سلاكير_ديالوج` | `slacker.Dialog` | دالة |
| `سلاكير_ديالوج_افتح` | `slacker.Dialog.open` | دالة |
| `سلاكير_ريسبونس` | `slacker.Response` | دالة |
| `سلاكير_ريكتيونس` | `slacker.Reactions` | دالة |
| `سلاكير_ريكتيونس_أضف` | `slacker.Reactions.add` | دالة |
| `سلاكير_ريكتيونس_احذف` | `slacker.Reactions.remove` | دالة |
| `سلاكير_ريكتيونس_جلب` | `slacker.Reactions.get` | دالة |
| `سلاكير_ريكتيونس_قائمة` | `slacker.Reactions.list` | دالة |
| `سلاكير_ريمينديرس` | `slacker.Reminders` | دالة |
| `سلاكير_ريمينديرس_أضف` | `slacker.Reminders.add` | دالة |
| `سلاكير_ريمينديرس_احذف` | `slacker.Reminders.delete` | دالة |
| `سلاكير_ريمينديرس_قائمة` | `slacker.Reminders.list` | دالة |
| `سلاكير_ريمينديرس_كومبليت` | `slacker.Reminders.complete` | دالة |
| `سلاكير_ريمينديرس_معلومات` | `slacker.Reminders.info` | دالة |
| `سلاكير_ستارس` | `slacker.Stars` | دالة |
| `سلاكير_ستارس_أضف` | `slacker.Stars.add` | دالة |
| `سلاكير_ستارس_احذف` | `slacker.Stars.remove` | دالة |
| `سلاكير_ستارس_قائمة` | `slacker.Stars.list` | دالة |
| `سلاكير_سلاكير` | `slacker.Slacker` | دالة |
| `سلاكير_سيرتش` | `slacker.Search` | دالة |
| `سلاكير_سيرتش_فيليس` | `slacker.Search.files` | دالة |
| `سلاكير_سيرتش_كل` | `slacker.Search.all` | دالة |
| `سلاكير_سيرتش_ميساجيس` | `slacker.Search.messages` | دالة |
| `سلاكير_فيليس` | `slacker.Files` | دالة |
| `سلاكير_فيليس_احذف` | `slacker.Files.delete` | دالة |
| `سلاكير_فيليس_ريفوك_بوبليك_ورل` | `slacker.Files.revoke_public_url` | دالة |
| `سلاكير_فيليس_شاريد_بوبليك_ورل` | `slacker.Files.shared_public_url` | دالة |
| `سلاكير_فيليس_قائمة` | `slacker.Files.list` | دالة |
| `سلاكير_فيليس_كومينتس` | `slacker.FilesComments` | دالة |
| `سلاكير_فيليس_كومينتس_أضف` | `slacker.FilesComments.add` | دالة |
| `سلاكير_فيليس_كومينتس_احذف` | `slacker.FilesComments.delete` | دالة |
| `سلاكير_فيليس_كومينتس_يديت` | `slacker.FilesComments.edit` | دالة |
| `سلاكير_فيليس_معلومات` | `slacker.Files.info` | دالة |
| `سلاكير_فيليس_وبلود` | `slacker.Files.upload` | دالة |
| `سلاكير_كونفيرساتيونس` | `slacker.Conversations` | دالة |
| `سلاكير_كونفيرساتيونس_أغلق` | `slacker.Conversations.close` | دالة |
| `سلاكير_كونفيرساتيونس_إنشاء` | `slacker.Conversations.create` | دالة |
| `سلاكير_كونفيرساتيونس_اربط` | `slacker.Conversations.join` | دالة |
| `سلاكير_كونفيرساتيونس_ارتشيف` | `slacker.Conversations.archive` | دالة |
| `سلاكير_كونفيرساتيونس_افتح` | `slacker.Conversations.open` | دالة |
| `سلاكير_كونفيرساتيونس_ريبليس` | `slacker.Conversations.replies` | دالة |
| `سلاكير_كونفيرساتيونس_رينام` | `slacker.Conversations.rename` | دالة |
| `سلاكير_كونفيرساتيونس_ضبط_بوربوس` | `slacker.Conversations.set_purpose` | دالة |
| `سلاكير_كونفيرساتيونس_ضبط_توبيك` | `slacker.Conversations.set_topic` | دالة |
| `سلاكير_كونفيرساتيونس_قائمة` | `slacker.Conversations.list` | دالة |
| `سلاكير_كونفيرساتيونس_كيك` | `slacker.Conversations.kick` | دالة |
| `سلاكير_كونفيرساتيونس_ليف` | `slacker.Conversations.leave` | دالة |
| `سلاكير_كونفيرساتيونس_معلومات` | `slacker.Conversations.info` | دالة |
| `سلاكير_كونفيرساتيونس_ميمبيرس` | `slacker.Conversations.members` | دالة |
| `سلاكير_كونفيرساتيونس_هيستوري` | `slacker.Conversations.history` | دالة |
| `سلاكير_كونفيرساتيونس_ونارتشيف` | `slacker.Conversations.unarchive` | دالة |
| `سلاكير_كونفيرساتيونس_ينفيت` | `slacker.Conversations.invite` | دالة |
| `سلاكير_ميجراتيون` | `slacker.Migration` | دالة |
| `سلاكير_ميجراتيون_يكستشانج` | `slacker.Migration.exchange` | دالة |
| `سلاكير_وتيليتيس_جلب_ابي_ورل` | `slacker.utilities.get_api_url` | دالة |
| `سلاكير_وتيليتيس_جلب_عنصر_يد_حسب_اسم` | `slacker.utilities.get_item_id_by_name` | دالة |
| `سلاكير_وسير_جراوبس` | `slacker.UserGroups` | دالة |
| `سلاكير_وسير_جراوبس_إنشاء` | `slacker.UserGroups.create` | دالة |
| `سلاكير_وسير_جراوبس_حدّث` | `slacker.UserGroups.update` | دالة |
| `سلاكير_وسير_جراوبس_ديسابل` | `slacker.UserGroups.disable` | دالة |
| `سلاكير_وسير_جراوبس_قائمة` | `slacker.UserGroups.list` | دالة |
| `سلاكير_وسير_جراوبس_وسيرس` | `slacker.UserGroupsUsers` | دالة |
| `سلاكير_وسير_جراوبس_وسيرس_حدّث` | `slacker.UserGroupsUsers.update` | دالة |
| `سلاكير_وسير_جراوبس_وسيرس_قائمة` | `slacker.UserGroupsUsers.list` | دالة |
| `سلاكير_وسير_جراوبس_ينابل` | `slacker.UserGroups.enable` | دالة |
| `سلاكير_وسيرس` | `slacker.Users` | دالة |
| `سلاكير_وسيرس_ادمين` | `slacker.UsersAdmin` | دالة |
| `سلاكير_وسيرس_ادمين_ينفيت` | `slacker.UsersAdmin.invite` | دالة |
| `سلاكير_وسيرس_بروفيل` | `slacker.UsersProfile` | دالة |
| `سلاكير_وسيرس_بروفيل_جلب` | `slacker.UsersProfile.get` | دالة |
| `سلاكير_وسيرس_بروفيل_ضبط` | `slacker.UsersProfile.set` | دالة |
| `سلاكير_وسيرس_جلب_بريسينك` | `slacker.Users.get_presence` | دالة |
| `سلاكير_وسيرس_جلب_وسير_يد` | `slacker.Users.get_user_id` | دالة |
| `سلاكير_وسيرس_ضبط_اكتيف` | `slacker.Users.set_active` | دالة |
| `سلاكير_وسيرس_ضبط_بريسينك` | `slacker.Users.set_presence` | دالة |
| `سلاكير_وسيرس_قائمة` | `slacker.Users.list` | دالة |
| `سلاكير_وسيرس_معلومات` | `slacker.Users.info` | دالة |
| `سلاكير_وسيرس_يدينتيتي` | `slacker.Users.identity` | دالة |
| `سلاكير_يموجي` | `slacker.Emoji` | دالة |
| `سلاكير_يموجي_قائمة` | `slacker.Emoji.list` | دالة |
| `سلاكير_ينكومينج_ويبهوك` | `slacker.IncomingWebhook` | دالة |
| `سلاكير_ينكومينج_ويبهوك_بوست` | `slacker.IncomingWebhook.post` | دالة |
| `سلاكير_افتراضي_WAIT` | `slacker.DEFAULT_WAIT` | ثابت |
| `سلاكير_افتراضي_ريتريس` | `slacker.DEFAULT_RETRIES` | ثابت |
| `سلاكير_افتراضي_مهلة` | `slacker.DEFAULT_TIMEOUT` | ثابت |
| `سلاكير_بريسينك_AWAY` | `slacker.Presence.AWAY` | ثابت |
| `سلاكير_بريسينك_اكتيف` | `slacker.Presence.ACTIVE` | ثابت |
