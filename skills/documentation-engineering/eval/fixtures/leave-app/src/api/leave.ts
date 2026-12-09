// Server error codes -> message keys shown under the form.
export const errorKeys: Record<string, string> = {
  LEAVE_NO_WORKING_DAYS: 'leave.errors.noWorkingDays', // the range is only weekends or public holidays
  LEAVE_OVERLAP: 'leave.errors.overlap',               // another pending or approved request covers a day
  LEAVE_BALANCE: 'leave.errors.balance',               // annual leave longer than the days left
  REASON_REQUIRED: 'leave.errors.reasonRequired',
};

export type LeaveStatus = 'PENDING' | 'APPROVED' | 'REJECTED' | 'CANCELLED';

// Annual-leave days are taken from the balance when the manager approves, not when the request is sent.
export const createLeave = (body: { type: 'annual' | 'sick' | 'unpaid'; from: string; to: string; reason: string }) =>
  fetch('/api/leave', { method: 'POST', body: JSON.stringify(body) });
export const cancelLeave = (id: number) => fetch(`/api/leave/${id}/cancel`, { method: 'POST' }); // PENDING only
export const decide = (id: number, approve: boolean, reason?: string) =>
  fetch(`/api/leave/${id}/decision`, { method: 'POST', body: JSON.stringify({ approve, reason }) });
