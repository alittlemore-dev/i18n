from collections.abc import Mapping

from core.i18n.enums import LanguageEnum

MESSAGES: Mapping[LanguageEnum, Mapping[str, str]] = {
    LanguageEnum.RU: {"updates.unavailable": "Не удалось загрузить обновления."},
    LanguageEnum.EN: {"updates.unavailable": "Could not load updates."},
}
