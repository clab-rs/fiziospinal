// Slobodni termini za jedan dan, po istim pravilima kao Chronos (radno vreme, pauza, slotSizeMin, bookingLimit*).
const pad = n => String(n).padStart(2, '0');
export const toMin = t => { const [h, m] = t.split(':').map(Number); return h * 60 + m; };
export const toHHMM = m => `${pad(Math.floor(m / 60))}:${pad(m % 60)}`;
export const ymd = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
export const isoDay = d => d.getDay() || 7; // 1 = pon ... 7 = ned, kao Dart weekday

function dateLocked(room, date, today) {
  if (room.bookingLimitDate && date > room.bookingLimitDate) return true;
  if (room.bookingLimitDays > 0) {
    const max = new Date(today); max.setDate(max.getDate() + room.bookingLimitDays);
    if (date > ymd(max)) return true;
  }
  return false;
}

/**
 * rooms: Room dokumenti ({id, order, workStart, workEnd, slotSizeMin, isPaused, breakStart, breakEnd, bookingLimit*})
 * appts: termini tog dana (sve sobe), polja room_id, time_slot, duration
 * now: Date (trenutak), endCap: 'HH:MM' ili null (npr. subotom ranije)
 * Vraća [{time, roomId, duration}] sortirano; za isto vreme prednost ima radilište sa manjim `order`.
 */
export function freeSlots({ rooms, appts, date, now, endCap = null }) {
  const today = ymd(now);
  if (date < today) return [];
  const nowMin = date === today ? now.getHours() * 60 + now.getMinutes() : -1;
  const byTime = new Map();
  for (const room of [...rooms].sort((a, b) => (a.order ?? 0) - (b.order ?? 0))) {
    if (dateLocked(room, date, now)) continue;
    const step = room.slotSizeMin || 15;
    // Firestore pravila primaju samo 07:00–23:59
    const start = Math.max(toMin(room.workStart || '08:00'), 7 * 60);
    let end = toMin(room.workEnd || '20:00');
    if (endCap) end = Math.min(end, toMin(endCap));
    const hasBreak = room.isPaused && room.breakStart && room.breakEnd;
    const taken = appts.filter(a => a.room_id === room.id)
      .map(a => [toMin(a.time_slot), toMin(a.time_slot) + (a.duration || 15)]);
    for (let s = start; s + step <= end; s += step) {
      if (s <= nowMin) continue;
      if (hasBreak && s < toMin(room.breakEnd) && toMin(room.breakStart) < s + step) continue;
      if (taken.some(([a, b]) => s < b && a < s + step)) continue;
      const time = toHHMM(s);
      if (!byTime.has(time)) byTime.set(time, { time, roomId: room.id, duration: step });
    }
  }
  return [...byTime.values()].sort((a, b) => a.time.localeCompare(b.time));
}
