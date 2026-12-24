class TicketDispenser {
  constructor() { this.next = new Map(); }
  take(queue) {
    const n = (this.next.get(queue) ?? 0) + 1; this.next.set(queue, n);
    return `${queue}-${String(n).padStart(3, '0')}`;
  }
}
module.exports = { TicketDispenser };
