// node landing/slots.test.mjs
import assert from 'node:assert/strict';
import { freeSlots } from './slots.js';

const r1 = { id: 'r1', order: 0, workStart: '08:00', workEnd: '10:00', slotSizeMin: 30 };
const r2 = { id: 'r2', order: 1, workStart: '08:00', workEnd: '09:00', slotSizeMin: 30 };
const morning = new Date(2026, 11, 7, 6, 0); // pon 07.12.2026 06:00
const times = s => s.map(x => x.time + '@' + x.roomId);

// prazan dan: r1 ima prednost za isto vreme
assert.deepEqual(times(freeSlots({ rooms: [r2, r1], appts: [], date: '2026-12-07', now: morning })),
  ['08:00@r1', '08:30@r1', '09:00@r1', '09:30@r1']);

// zauzeto u r1 -> pada na r2; termin od 45 min blokira i sledeći slot
const appts = [{ room_id: 'r1', time_slot: '08:00', duration: 45 }];
assert.deepEqual(times(freeSlots({ rooms: [r1, r2], appts, date: '2026-12-07', now: morning })),
  ['08:00@r2', '08:30@r2', '09:00@r1', '09:30@r1']);

// prošlo vreme danas se ne nudi, prošli dan je prazan
assert.deepEqual(times(freeSlots({ rooms: [r1], appts: [], date: '2026-12-07', now: new Date(2026, 11, 7, 9, 0) })), ['09:30@r1']);
assert.deepEqual(freeSlots({ rooms: [r1], appts: [], date: '2026-12-06', now: morning }), []);

// pauza, skraćeni kraj (subota) i limit unapred
const withBreak = { ...r1, isPaused: true, breakStart: '08:30', breakEnd: '09:00' };
assert.deepEqual(times(freeSlots({ rooms: [withBreak], appts: [], date: '2026-12-07', now: morning, endCap: '09:30' })), ['08:00@r1', '09:00@r1']);
assert.deepEqual(freeSlots({ rooms: [{ ...r1, bookingLimitDays: 3 }], appts: [], date: '2026-12-11', now: morning }), []);
assert.deepEqual(freeSlots({ rooms: [{ ...r1, bookingLimitDate: '2026-12-10' }], appts: [], date: '2026-12-11', now: morning }), []);

console.log('slots: ok');
