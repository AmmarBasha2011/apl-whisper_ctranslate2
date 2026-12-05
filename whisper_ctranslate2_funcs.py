"""مولّد تلقائياً — مكتبة whisper_ctranslate2 لـ APL.

مكتبة whisper_ctranslate2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية whisper_ctranslate2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHISPER_CTRANSLATE2_FUNCS = {
    "وهيسبير_كترانسلات_2_ترانسكريب_ترانسكريب": "whisper_ctranslate2.transcribe.Transcribe",
    "وهيسبير_كترانسلات_2_ترانسكريب_ترانسكريب_ينفيرينك": "whisper_ctranslate2.transcribe.Transcribe.inference",
    "وهيسبير_كترانسلات_2_ترانسكريب_ترانسكريبتيون_خيارات": "whisper_ctranslate2.transcribe.TranscriptionOptions",
    "وهيسبير_كترانسلات_2_ترانسكريب_ماك_ساف": "whisper_ctranslate2.transcribe.make_safe",
    "وهيسبير_كترانسلات_2_دياريزاتيون_دياريزاتيون": "whisper_ctranslate2.diarization.Diarization",
    "وهيسبير_كترانسلات_2_دياريزاتيون_دياريزاتيون_اسيجن_سبيكيرس_إلى_سيجمينتس": "whisper_ctranslate2.diarization.Diarization.assign_speakers_to_segments",
    "وهيسبير_كترانسلات_2_دياريزاتيون_دياريزاتيون_شغّل_موديل": "whisper_ctranslate2.diarization.Diarization.run_model",
    "وهيسبير_كترانسلات_2_دياريزاتيون_دياريزاتيون_ضبط_ثريدس": "whisper_ctranslate2.diarization.Diarization.set_threads",
    "وهيسبير_كترانسلات_2_دياريزاتيون_دياريزاتيون_ونلود_موديل": "whisper_ctranslate2.diarization.Diarization.unload_model",
    "وهيسبير_كترانسلات_2_كوماندلين_كوماند_سطر": "whisper_ctranslate2.commandline.CommandLine",
    "وهيسبير_كترانسلات_2_كوماندلين_كوماند_سطر_اقرأ_كوماند_سطر": "whisper_ctranslate2.commandline.CommandLine.read_command_line",
    "وهيسبير_كترانسلات_2_لانجواجيس_فروم_لانجواج_إلى_يسو_كود": "whisper_ctranslate2.languages.from_language_to_iso_code",
    "وهيسبير_كترانسلات_2_ليف_ليف": "whisper_ctranslate2.live.Live",
    "وهيسبير_كترانسلات_2_ليف_ليف_بروسيس": "whisper_ctranslate2.live.Live.process",
    "وهيسبير_كترانسلات_2_ليف_ليف_رد_نداء": "whisper_ctranslate2.live.Live.callback",
    "وهيسبير_كترانسلات_2_ليف_ليف_فورك_نوت_افيلابل_استثناء": "whisper_ctranslate2.live.Live.force_not_available_exception",
    "وهيسبير_كترانسلات_2_ليف_ليف_ليستين": "whisper_ctranslate2.live.Live.listen",
    "وهيسبير_كترانسلات_2_ليف_ليف_هل_افيلابل": "whisper_ctranslate2.live.Live.is_available",
    "وهيسبير_كترانسلات_2_ليف_ليف_ينفيرينك": "whisper_ctranslate2.live.Live.inference",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_JSON": "whisper_ctranslate2.writers.WriteJSON",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_JSON_اكتب_نتيجة": "whisper_ctranslate2.writers.WriteJSON.write_result",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_SRT": "whisper_ctranslate2.writers.WriteSRT",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_SRT_اكتب_نتيجة": "whisper_ctranslate2.writers.WriteSRT.write_result",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_TSV": "whisper_ctranslate2.writers.WriteTSV",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_TSV_اكتب_نتيجة": "whisper_ctranslate2.writers.WriteTSV.write_result",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_TXT": "whisper_ctranslate2.writers.WriteTXT",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_TXT_اكتب_نتيجة": "whisper_ctranslate2.writers.WriteTXT.write_result",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_VTT": "whisper_ctranslate2.writers.WriteVTT",
    "وهيسبير_كترانسلات_2_وريتيرس_اكتب_VTT_اكتب_نتيجة": "whisper_ctranslate2.writers.WriteVTT.write_result",
    "وهيسبير_كترانسلات_2_وريتيرس_جلب_وريتير": "whisper_ctranslate2.writers.get_writer",
    "وهيسبير_كترانسلات_2_وريتيرس_سوبتيتليس_وريتير": "whisper_ctranslate2.writers.SubtitlesWriter",
    "وهيسبير_كترانسلات_2_وريتيرس_سوبتيتليس_وريتير_فورمات_تيميستامب": "whisper_ctranslate2.writers.SubtitlesWriter.format_timestamp",
    "وهيسبير_كترانسلات_2_وريتيرس_سوبتيتليس_وريتير_كرر_نتيجة": "whisper_ctranslate2.writers.SubtitlesWriter.iterate_result",
    "وهيسبير_كترانسلات_2_وريتيرس_فورمات_تيميستامب": "whisper_ctranslate2.writers.format_timestamp",
    "وهيسبير_كترانسلات_2_وريتيرس_نتيجة_وريتير": "whisper_ctranslate2.writers.ResultWriter",
    "وهيسبير_كترانسلات_2_وريتيرس_نتيجة_وريتير_اكتب_نتيجة": "whisper_ctranslate2.writers.ResultWriter.write_result",
    "وهيسبير_كترانسلات_2_وهيسبير_كترانسلات_2_جلب_ترانسكريبتيون_خيارات": "whisper_ctranslate2.whisper_ctranslate2.get_transcription_options",
    "وهيسبير_كترانسلات_2_وهيسبير_كترانسلات_2_جلب_دياريزاتيون": "whisper_ctranslate2.whisper_ctranslate2.get_diarization",
    "وهيسبير_كترانسلات_2_وهيسبير_كترانسلات_2_جلب_لانجواج": "whisper_ctranslate2.whisper_ctranslate2.get_language",
    "وهيسبير_كترانسلات_2_وهيسبير_كترانسلات_2_مين": "whisper_ctranslate2.whisper_ctranslate2.main",
    "وهيسبير_كترانسلات_2_يكسيت_كود_يكسيت_كود": "whisper_ctranslate2.exit_code.ExitCode",
}

WHISPER_CTRANSLATE2_CONSTS = {
    "وهيسبير_كترانسلات_2_يكسيت_كود_يكسيت_كود_رونتيم_ERROR": "whisper_ctranslate2.exit_code.ExitCode.RUNTIME_ERROR",
}

IMPORT_MODULES = ['whisper_ctranslate2', 'whisper_ctranslate2.commandline', 'whisper_ctranslate2.diarization', 'whisper_ctranslate2.exit_code', 'whisper_ctranslate2.languages', 'whisper_ctranslate2.live', 'whisper_ctranslate2.transcribe', 'whisper_ctranslate2.whisper_ctranslate2', 'whisper_ctranslate2.writers']
IMPORT_CHECK = r"(?<![\w.])(?:whisper_ctranslate2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHISPER_CTRANSLATE2_HELP = [
    "# whisper_ctranslate2 - مكتبة whisper_ctranslate2 للغة APL",
]

_WHISPER_CTRANSLATE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _whisper_ctranslate2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHISPER_CTRANSLATE2_CONSTS:
        return WHISPER_CTRANSLATE2_CONSTS[word]
    if word in WHISPER_CTRANSLATE2_FUNCS:
        return WHISPER_CTRANSLATE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHISPER_CTRANSLATE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHISPER_CTRANSLATE2_TOKEN.sub(_whisper_ctranslate2_replace, text)
