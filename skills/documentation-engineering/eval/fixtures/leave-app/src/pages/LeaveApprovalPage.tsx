import { useTranslation } from 'react-i18next';
import { decide } from '../api/leave';

// Menu item nav.approvals, visible to managers only. Lists PENDING requests of the manager's own department.
// Approve decides at once; Reject opens a dialog where approval.rejectReason is required, then approval.confirm.
// The employee gets an in-app notification (bell): notify.approved or notify.rejected.
export function LeaveApprovalPage({ pending }: Props) {
  const { t } = useTranslation();
  if (!pending.length) return <Empty text={t('approval.empty')} />;
  return (
    <Page title={t('approval.title')}>
      {pending.map((r) => (
        <Card key={r.id}>
          <Button onClick={() => decide(r.id, true)}>{t('approval.approve')}</Button>
          <Button onClick={() => openReject(r.id)}>{t('approval.reject')}</Button>
        </Card>
      ))}
      <Dialog title={t('approval.reject')}>
        <TextArea label={t('approval.rejectReason')} required />
        <Button onClick={submitReject}>{t('approval.confirm')}</Button>
      </Dialog>
    </Page>
  );
}
