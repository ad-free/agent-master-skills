import { useTranslation } from 'react-i18next';
import { cancelLeave, createLeave, errorKeys } from '../api/leave';

// Menu item nav.leave. Shows the balance, the user's requests with a status badge, and the new-request drawer.
export function LeaveRequestPage({ requests, balance }: Props) {
  const { t } = useTranslation();
  return (
    <Page title={t('leave.title')}>
      <Stat label={t('leave.balance')} value={balance} />
      <Button onClick={openDrawer}>{t('leave.new')}</Button>
      <Table rows={requests} columns={[
        { key: 'type', render: (r) => t(`leave.types.${r.type}`) },
        { key: 'from' }, { key: 'to' },
        { key: 'status', render: (r) => <Badge>{t(`leave.status.${r.status.toLowerCase()}`)}</Badge> },
        // Cancel only while the manager has not decided; asks leave.cancelConfirm, then leave.yes.
        { key: 'actions', render: (r) => r.status === 'PENDING' && <Button onClick={() => confirmCancel(r.id)}>{t('leave.cancel')}</Button> },
      ]} />
      <Drawer title={t('leave.new')}>
        <Select label={t('leave.type')} options={['annual', 'sick', 'unpaid'].map((k) => t(`leave.types.${k}`))} />
        <DateInput label={t('leave.from')} />
        <DateInput label={t('leave.to')} />
        <TextArea label={t('leave.reason')} required />
        <Button type="submit">{t('leave.submit')}</Button>
        {/* error: t(errorKeys[code]) under the form */}
      </Drawer>
    </Page>
  );
}
