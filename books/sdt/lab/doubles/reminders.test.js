const test = require('node:test'); const assert = require('node:assert/strict');
const { ReminderService } = require('./reminders');
const H = 3600e3, NOW = Date.UTC(2027, 0, 12, 9, 0);
const fakeClock = { now: () => NOW };                                       // fake: fixed time
class InMemoryAppointments {                                                // fake: real logic, no DB
  constructor(rows) { this.rows = rows; }
  async startingBetween(a, b) { return this.rows.filter(r => r.startsAt >= a && r.startsAt < b); }
  async markReminded(id) { this.rows.find(r => r.id === id).reminded = true; }
}
test('sends one SMS per appointment starting in ~24 h (mock verifies calls)', async (t) => {
  const sms = { send: t.mock.fn(async () => {}) };                          // mock: records calls
  const repo = new InMemoryAppointments([
    { id: 1, phone: '+3620111', startsAt: NOW + 24 * H },
    { id: 2, phone: '+3620222', startsAt: NOW + 48 * H },                  // too far
    { id: 3, phone: '+3620333', startsAt: NOW + 24 * H, reminded: true }]);
  const sent = await new ReminderService({ clock: fakeClock, appointments: repo, sms }).sendDue();
  assert.equal(sent, 1);
  assert.equal(sms.send.mock.callCount(), 1);
  assert.deepEqual(sms.send.mock.calls[0].arguments, ['+3620111', 'Reminder: appointment at 09:00 UTC']);
});
test('running twice sends nothing new (state checked, not calls)', async (t) => {
  const sms = { send: t.mock.fn(async () => {}) };
  const repo = new InMemoryAppointments([{ id: 1, phone: '+3620111', startsAt: NOW + 24 * H }]);
  const svc = new ReminderService({ clock: fakeClock, appointments: repo, sms });
  await svc.sendDue(); const second = await svc.sendDue();
  assert.equal(second, 0); assert.equal(repo.rows[0].reminded, true);
});
test('SMS failure leaves the appointment unreminded (stub throws)', async () => {
  const sms = { send: async () => { throw new Error('gateway 503'); } };     // stub: canned failure
  const repo = new InMemoryAppointments([{ id: 1, phone: '+3620111', startsAt: NOW + 24 * H }]);
  await assert.rejects(new ReminderService({ clock: fakeClock, appointments: repo, sms }).sendDue(), /503/);
  assert.equal(repo.rows[0].reminded, undefined);
});
