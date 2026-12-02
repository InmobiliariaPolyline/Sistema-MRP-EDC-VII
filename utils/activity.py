"""Aviso de inactividad: el plan gratuito de Supabase pausa el proyecto tras una semana sin uso.

Cuando eso pasa, la app muestra «No hay conexión con la base de datos» y parece un error del sistema. Para que nadie lo confunda, el administrador
ve un aviso en el Dashboard cuando hace varios días que no se registra actividad (antes de que llegue a la semana)."""
from __future__ import annotations

from datetime import datetime, timezone

from utils import clock

PAUSE_AFTER_DAYS = 7
WARN_FROM_DAYS = 4          # el aviso aparece desde el día 4 sin actividad, con margen antes de la pausa


def last_activity(audit) -> datetime | None:
    """La marca de tiempo de la última acción anotada en el historial (None si no hay ninguna)."""
    if audit is None or len(audit) == 0 or "created_at" not in audit.columns:
        return None
    moments = [m for m in (clock.parse(v) for v in audit["created_at"]) if m is not None]
    return max(moments) if moments else None


def idle_days(last: datetime | None, now: datetime | None = None) -> int | None:
    if last is None:
        return None
    return max(((now or datetime.now(timezone.utc)) - last).days, 0)


def pause_notice(days: int | None) -> str | None:
    """El texto del aviso según los días sin actividad, o None si todavía no toca avisar."""
    if days is None or days < WARN_FROM_DAYS:
        return None
    how = (f"Hace {days} días que no se registra actividad en el sistema. " if days < PAUSE_AFTER_DAYS
           else f"Hace {days} días que no se registra actividad: el proyecto de Supabase puede haberse pausado. ")
    return (
        how + "Supabase pausa los proyectos gratuitos tras 7 días sin uso. Si aparece «No hay conexión con la base de datos», no es un error del sistema: "
        "entra a supabase.com, abre el proyecto y pulsa «Resume project» (los datos se conservan)."
    )
