class TicketDispenser {
  constructor(today = () => new Date().toISOString().slice(0, 10)) { this.today = today; this.next = new Map(); }
  take(queue) {
    const key = `${this.today()}|${queue}`;                       // counter per day and queue
    const n = (this.next.get(key) ?? 0) + 1; this.next.set(key, n);
    return `${queue}-${String(n).padStart(3, '0')}`;
  }
}
module.exports = { TicketDispenser };
