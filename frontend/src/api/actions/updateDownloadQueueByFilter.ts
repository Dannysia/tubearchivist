import APIClient from '../../functions/APIClient';

type FilterType = 'ignore' | 'pending';
export type DownloadQueueStatus = 'ignore' | 'pending' | 'priority' | 'clear_error';

const updateDownloadQueueByFilter = async (
  filter: FilterType,
  channel: string | null,
  vid_type: string | null,
  error: string | null,
  status: DownloadQueueStatus,
  errorText?: string,
  maxAgeDays?: string | null,
) => {
  const searchParams = new URLSearchParams();
  if (filter) searchParams.append('filter', filter);
  if (channel) searchParams.append('channel', channel);
  if (vid_type) searchParams.append('vid_type', vid_type);
  if (error) searchParams.append('error', error);
  if (errorText) searchParams.append('error_text', errorText);
  if (maxAgeDays) searchParams.append('max_age_days', maxAgeDays);

  return APIClient(`/api/download/?${searchParams.toString()}`, {
    method: 'PATCH',
    body: { status: status },
  });
};

export default updateDownloadQueueByFilter;
