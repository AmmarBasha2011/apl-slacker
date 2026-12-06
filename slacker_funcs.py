"""مولّد تلقائياً — مكتبة slacker لـ APL.

مكتبة slacker — مكتبة slacker للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slacker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLACKER_FUNCS = {
    "سلاكير_API": "slacker.API",
    "سلاكير_API_تيست": "slacker.API.test",
    "سلاكير_DND": "slacker.DND",
    "سلاكير_DND_تيم_معلومات": "slacker.DND.team_info",
    "سلاكير_DND_ضبط_سنوز": "slacker.DND.set_snooze",
    "سلاكير_DND_معلومات": "slacker.DND.info",
    "سلاكير_DND_نهاية_دند": "slacker.DND.end_dnd",
    "سلاكير_DND_نهاية_سنوز": "slacker.DND.end_snooze",
    "سلاكير_IDP_جراوبس": "slacker.IDPGroups",
    "سلاكير_IDP_جراوبس_قائمة": "slacker.IDPGroups.list",
    "سلاكير_IM": "slacker.IM",
    "سلاكير_IM_أغلق": "slacker.IM.close",
    "سلاكير_IM_افتح": "slacker.IM.open",
    "سلاكير_IM_ريبليس": "slacker.IM.replies",
    "سلاكير_IM_قائمة": "slacker.IM.list",
    "سلاكير_IM_مارك": "slacker.IM.mark",
    "سلاكير_IM_هيستوري": "slacker.IM.history",
    "سلاكير_MPIM": "slacker.MPIM",
    "سلاكير_MPIM_أغلق": "slacker.MPIM.close",
    "سلاكير_MPIM_افتح": "slacker.MPIM.open",
    "سلاكير_MPIM_ريبليس": "slacker.MPIM.replies",
    "سلاكير_MPIM_قائمة": "slacker.MPIM.list",
    "سلاكير_MPIM_مارك": "slacker.MPIM.mark",
    "سلاكير_MPIM_هيستوري": "slacker.MPIM.history",
    "سلاكير_O_اوث": "slacker.OAuth",
    "سلاكير_O_اوث_اكسيس": "slacker.OAuth.access",
    "سلاكير_O_اوث_توكين": "slacker.OAuth.token",
    "سلاكير_RTM": "slacker.RTM",
    "سلاكير_RTM_بدء": "slacker.RTM.start",
    "سلاكير_RTM_كونيكت": "slacker.RTM.connect",
    "سلاكير_أساس_API": "slacker.BaseAPI",
    "سلاكير_أساس_API_بوست": "slacker.BaseAPI.post",
    "سلاكير_أساس_API_جلب": "slacker.BaseAPI.get",
    "سلاكير_ابس": "slacker.Apps",
    "سلاكير_ابس_بيرميسيونس": "slacker.AppsPermissions",
    "سلاكير_ابس_بيرميسيونس_ريكويست": "slacker.AppsPermissions.request",
    "سلاكير_ابس_بيرميسيونس_معلومات": "slacker.AppsPermissions.info",
    "سلاكير_ابس_ونينستال": "slacker.Apps.uninstall",
    "سلاكير_اوث": "slacker.Auth",
    "سلاكير_اوث_تيست": "slacker.Auth.test",
    "سلاكير_اوث_ريفوك": "slacker.Auth.revoke",
    "سلاكير_بريسينك": "slacker.Presence",
    "سلاكير_بريسينك_ضبط": "slacker.Presence.set",
    "سلاكير_بوتس": "slacker.Bots",
    "سلاكير_بوتس_معلومات": "slacker.Bots.info",
    "سلاكير_بينس": "slacker.Pins",
    "سلاكير_بينس_أضف": "slacker.Pins.add",
    "سلاكير_بينس_احذف": "slacker.Pins.remove",
    "سلاكير_بينس_قائمة": "slacker.Pins.list",
    "سلاكير_تشات": "slacker.Chat",
    "سلاكير_تشات_احذف": "slacker.Chat.delete",
    "سلاكير_تشات_بوست_ميساج": "slacker.Chat.post_message",
    "سلاكير_تشات_بوست_يفيميرال": "slacker.Chat.post_ephemeral",
    "سلاكير_تشات_جلب_بيرمالينك": "slacker.Chat.get_permalink",
    "سلاكير_تشات_حدّث": "slacker.Chat.update",
    "سلاكير_تشات_كوماند": "slacker.Chat.command",
    "سلاكير_تشات_مي_ميساج": "slacker.Chat.me_message",
    "سلاكير_تشات_ونفورل": "slacker.Chat.unfurl",
    "سلاكير_تشانيلس": "slacker.Channels",
    "سلاكير_تشانيلس_إنشاء": "slacker.Channels.create",
    "سلاكير_تشانيلس_اربط": "slacker.Channels.join",
    "سلاكير_تشانيلس_ارتشيف": "slacker.Channels.archive",
    "سلاكير_تشانيلس_جلب_تشانيل_يد": "slacker.Channels.get_channel_id",
    "سلاكير_تشانيلس_ريبليس": "slacker.Channels.replies",
    "سلاكير_تشانيلس_رينام": "slacker.Channels.rename",
    "سلاكير_تشانيلس_ضبط_بوربوس": "slacker.Channels.set_purpose",
    "سلاكير_تشانيلس_ضبط_توبيك": "slacker.Channels.set_topic",
    "سلاكير_تشانيلس_قائمة": "slacker.Channels.list",
    "سلاكير_تشانيلس_كيك": "slacker.Channels.kick",
    "سلاكير_تشانيلس_ليف": "slacker.Channels.leave",
    "سلاكير_تشانيلس_مارك": "slacker.Channels.mark",
    "سلاكير_تشانيلس_معلومات": "slacker.Channels.info",
    "سلاكير_تشانيلس_هيستوري": "slacker.Channels.history",
    "سلاكير_تشانيلس_ونارتشيف": "slacker.Channels.unarchive",
    "سلاكير_تشانيلس_ينفيت": "slacker.Channels.invite",
    "سلاكير_تيم": "slacker.Team",
    "سلاكير_تيم_اكسيس_لوجس": "slacker.Team.access_logs",
    "سلاكير_تيم_بروفيل": "slacker.TeamProfile",
    "سلاكير_تيم_بروفيل_جلب": "slacker.TeamProfile.get",
    "سلاكير_تيم_بيلابل_معلومات": "slacker.Team.billable_info",
    "سلاكير_تيم_معلومات": "slacker.Team.info",
    "سلاكير_تيم_ينتيجراتيون_لوجس": "slacker.Team.integration_logs",
    "سلاكير_جراوبس": "slacker.Groups",
    "سلاكير_جراوبس_أغلق": "slacker.Groups.close",
    "سلاكير_جراوبس_إنشاء": "slacker.Groups.create",
    "سلاكير_جراوبس_إنشاء_تشيلد": "slacker.Groups.create_child",
    "سلاكير_جراوبس_ارتشيف": "slacker.Groups.archive",
    "سلاكير_جراوبس_افتح": "slacker.Groups.open",
    "سلاكير_جراوبس_ريبليس": "slacker.Groups.replies",
    "سلاكير_جراوبس_رينام": "slacker.Groups.rename",
    "سلاكير_جراوبس_ضبط_بوربوس": "slacker.Groups.set_purpose",
    "سلاكير_جراوبس_ضبط_توبيك": "slacker.Groups.set_topic",
    "سلاكير_جراوبس_قائمة": "slacker.Groups.list",
    "سلاكير_جراوبس_كيك": "slacker.Groups.kick",
    "سلاكير_جراوبس_ليف": "slacker.Groups.leave",
    "سلاكير_جراوبس_مارك": "slacker.Groups.mark",
    "سلاكير_جراوبس_معلومات": "slacker.Groups.info",
    "سلاكير_جراوبس_هيستوري": "slacker.Groups.history",
    "سلاكير_جراوبس_ونارتشيف": "slacker.Groups.unarchive",
    "سلاكير_جراوبس_ينفيت": "slacker.Groups.invite",
    "سلاكير_خطأ": "slacker.Error",
    "سلاكير_ديالوج": "slacker.Dialog",
    "سلاكير_ديالوج_افتح": "slacker.Dialog.open",
    "سلاكير_ريسبونس": "slacker.Response",
    "سلاكير_ريكتيونس": "slacker.Reactions",
    "سلاكير_ريكتيونس_أضف": "slacker.Reactions.add",
    "سلاكير_ريكتيونس_احذف": "slacker.Reactions.remove",
    "سلاكير_ريكتيونس_جلب": "slacker.Reactions.get",
    "سلاكير_ريكتيونس_قائمة": "slacker.Reactions.list",
    "سلاكير_ريمينديرس": "slacker.Reminders",
    "سلاكير_ريمينديرس_أضف": "slacker.Reminders.add",
    "سلاكير_ريمينديرس_احذف": "slacker.Reminders.delete",
    "سلاكير_ريمينديرس_قائمة": "slacker.Reminders.list",
    "سلاكير_ريمينديرس_كومبليت": "slacker.Reminders.complete",
    "سلاكير_ريمينديرس_معلومات": "slacker.Reminders.info",
    "سلاكير_ستارس": "slacker.Stars",
    "سلاكير_ستارس_أضف": "slacker.Stars.add",
    "سلاكير_ستارس_احذف": "slacker.Stars.remove",
    "سلاكير_ستارس_قائمة": "slacker.Stars.list",
    "سلاكير_سلاكير": "slacker.Slacker",
    "سلاكير_سيرتش": "slacker.Search",
    "سلاكير_سيرتش_فيليس": "slacker.Search.files",
    "سلاكير_سيرتش_كل": "slacker.Search.all",
    "سلاكير_سيرتش_ميساجيس": "slacker.Search.messages",
    "سلاكير_فيليس": "slacker.Files",
    "سلاكير_فيليس_احذف": "slacker.Files.delete",
    "سلاكير_فيليس_ريفوك_بوبليك_ورل": "slacker.Files.revoke_public_url",
    "سلاكير_فيليس_شاريد_بوبليك_ورل": "slacker.Files.shared_public_url",
    "سلاكير_فيليس_قائمة": "slacker.Files.list",
    "سلاكير_فيليس_كومينتس": "slacker.FilesComments",
    "سلاكير_فيليس_كومينتس_أضف": "slacker.FilesComments.add",
    "سلاكير_فيليس_كومينتس_احذف": "slacker.FilesComments.delete",
    "سلاكير_فيليس_كومينتس_يديت": "slacker.FilesComments.edit",
    "سلاكير_فيليس_معلومات": "slacker.Files.info",
    "سلاكير_فيليس_وبلود": "slacker.Files.upload",
    "سلاكير_كونفيرساتيونس": "slacker.Conversations",
    "سلاكير_كونفيرساتيونس_أغلق": "slacker.Conversations.close",
    "سلاكير_كونفيرساتيونس_إنشاء": "slacker.Conversations.create",
    "سلاكير_كونفيرساتيونس_اربط": "slacker.Conversations.join",
    "سلاكير_كونفيرساتيونس_ارتشيف": "slacker.Conversations.archive",
    "سلاكير_كونفيرساتيونس_افتح": "slacker.Conversations.open",
    "سلاكير_كونفيرساتيونس_ريبليس": "slacker.Conversations.replies",
    "سلاكير_كونفيرساتيونس_رينام": "slacker.Conversations.rename",
    "سلاكير_كونفيرساتيونس_ضبط_بوربوس": "slacker.Conversations.set_purpose",
    "سلاكير_كونفيرساتيونس_ضبط_توبيك": "slacker.Conversations.set_topic",
    "سلاكير_كونفيرساتيونس_قائمة": "slacker.Conversations.list",
    "سلاكير_كونفيرساتيونس_كيك": "slacker.Conversations.kick",
    "سلاكير_كونفيرساتيونس_ليف": "slacker.Conversations.leave",
    "سلاكير_كونفيرساتيونس_معلومات": "slacker.Conversations.info",
    "سلاكير_كونفيرساتيونس_ميمبيرس": "slacker.Conversations.members",
    "سلاكير_كونفيرساتيونس_هيستوري": "slacker.Conversations.history",
    "سلاكير_كونفيرساتيونس_ونارتشيف": "slacker.Conversations.unarchive",
    "سلاكير_كونفيرساتيونس_ينفيت": "slacker.Conversations.invite",
    "سلاكير_ميجراتيون": "slacker.Migration",
    "سلاكير_ميجراتيون_يكستشانج": "slacker.Migration.exchange",
    "سلاكير_وتيليتيس_جلب_ابي_ورل": "slacker.utilities.get_api_url",
    "سلاكير_وتيليتيس_جلب_عنصر_يد_حسب_اسم": "slacker.utilities.get_item_id_by_name",
    "سلاكير_وسير_جراوبس": "slacker.UserGroups",
    "سلاكير_وسير_جراوبس_إنشاء": "slacker.UserGroups.create",
    "سلاكير_وسير_جراوبس_حدّث": "slacker.UserGroups.update",
    "سلاكير_وسير_جراوبس_ديسابل": "slacker.UserGroups.disable",
    "سلاكير_وسير_جراوبس_قائمة": "slacker.UserGroups.list",
    "سلاكير_وسير_جراوبس_وسيرس": "slacker.UserGroupsUsers",
    "سلاكير_وسير_جراوبس_وسيرس_حدّث": "slacker.UserGroupsUsers.update",
    "سلاكير_وسير_جراوبس_وسيرس_قائمة": "slacker.UserGroupsUsers.list",
    "سلاكير_وسير_جراوبس_ينابل": "slacker.UserGroups.enable",
    "سلاكير_وسيرس": "slacker.Users",
    "سلاكير_وسيرس_ادمين": "slacker.UsersAdmin",
    "سلاكير_وسيرس_ادمين_ينفيت": "slacker.UsersAdmin.invite",
    "سلاكير_وسيرس_بروفيل": "slacker.UsersProfile",
    "سلاكير_وسيرس_بروفيل_جلب": "slacker.UsersProfile.get",
    "سلاكير_وسيرس_بروفيل_ضبط": "slacker.UsersProfile.set",
    "سلاكير_وسيرس_جلب_بريسينك": "slacker.Users.get_presence",
    "سلاكير_وسيرس_جلب_وسير_يد": "slacker.Users.get_user_id",
    "سلاكير_وسيرس_ضبط_اكتيف": "slacker.Users.set_active",
    "سلاكير_وسيرس_ضبط_بريسينك": "slacker.Users.set_presence",
    "سلاكير_وسيرس_قائمة": "slacker.Users.list",
    "سلاكير_وسيرس_معلومات": "slacker.Users.info",
    "سلاكير_وسيرس_يدينتيتي": "slacker.Users.identity",
    "سلاكير_يموجي": "slacker.Emoji",
    "سلاكير_يموجي_قائمة": "slacker.Emoji.list",
    "سلاكير_ينكومينج_ويبهوك": "slacker.IncomingWebhook",
    "سلاكير_ينكومينج_ويبهوك_بوست": "slacker.IncomingWebhook.post",
}

SLACKER_CONSTS = {
    "سلاكير_افتراضي_WAIT": "slacker.DEFAULT_WAIT",
    "سلاكير_افتراضي_ريتريس": "slacker.DEFAULT_RETRIES",
    "سلاكير_افتراضي_مهلة": "slacker.DEFAULT_TIMEOUT",
    "سلاكير_بريسينك_AWAY": "slacker.Presence.AWAY",
    "سلاكير_بريسينك_اكتيف": "slacker.Presence.ACTIVE",
}

IMPORT_MODULES = ['slacker', 'slacker.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:slacker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLACKER_HELP = [
    "# slacker - مكتبة slacker — مكتبة slacker للغة APL للغة APL",
]

_SLACKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slacker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLACKER_CONSTS:
        return SLACKER_CONSTS[word]
    if word in SLACKER_FUNCS:
        return SLACKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLACKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLACKER_TOKEN.sub(_slacker_replace, text)
