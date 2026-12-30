from collections.abc import Mapping

from core.i18n.enums import LanguageEnum

MESSAGES: Mapping[LanguageEnum, Mapping[str, str]] = {
    LanguageEnum.RU: {"siteBuild.unavailable": "Не удалось загрузить страницу о сайте."},
    LanguageEnum.EN: {"siteBuild.unavailable": "Could not load the site overview."},
}
