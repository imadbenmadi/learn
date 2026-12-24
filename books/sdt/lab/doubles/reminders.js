// Sends appointment reminders 24 h before; depends on a clock, a repository and an SMS gateway.
class ReminderService {
  constructor({ clock, appointments, sms }) { Object.assign(this, { clock, appointments, sms }); }
  async sendDue() {
    const now = this.clock.now();
    const due = await this.appointments.startingBetween(now + 23.5 * 3600e3, now + 24.5 * 3600e3);
    let sent = 0;
    for (const a of due) {
      if (a.reminded) continue;
      await this.sms.send(a.phone, `Reminder: appointment at ${new Date(a.startsAt).toISOString().slice(11, 16)} UTC`);
      await this.appointments.markReminded(a.id); sent++;
    }
    return sent;
  }
}
module.exports = { ReminderService };
