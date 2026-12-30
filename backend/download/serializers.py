"""download serializers"""

# pylint: disable=abstract-method

from common.serializers import PaginationSerializer, ValidateUnknownFieldsMixin
from rest_framework import serializers
from video.src.constants import VideoTypeEnum


class DownloadItemSerializer(serializers.Serializer):
    """serialize download item"""

    auto_start = serializers.BooleanField(required=False)
    channel_id = serializers.CharField()
    channel_indexed = serializers.BooleanField()
    channel_name = serializers.CharField()
    duration = serializers.CharField()
    message = serializers.CharField(required=False)
    published = serializers.CharField(allow_null=True)
    status = serializers.ChoiceField(
        choices=["pending", "ignore"], required=False
    )
    timestamp = serializers.IntegerField(allow_null=True)
    title = serializers.CharField()
    vid_thumb_url = serializers.CharField(allow_null=True)
    vid_type = serializers.ChoiceField(choices=VideoTypeEnum.values())
    youtube_id = serializers.CharField()
    _index = serializers.CharField(required=False)
    _score = serializers.IntegerField(required=False)


class DownloadListSerializer(serializers.Serializer):
    """serialize download list"""

    data = DownloadItemSerializer(many=True)
    paginate = PaginationSerializer()


class DownloadListQuerySerializer(
    ValidateUnknownFieldsMixin, serializers.Serializer
):
    """serialize query params for download list"""

    filter = serializers.ChoiceField(
        choices=["pending", "ignore"], required=False
    )
    vid_type = serializers.ChoiceField(
        choices=VideoTypeEnum.values_known(), required=False
    )
    channel = serializers.CharField(required=False, help_text="channel ID")
    page = serializers.IntegerField(required=False)
    q = serializers.CharField(required=False, help_text="Search Query")
    error = serializers.BooleanField(required=False, allow_null=True)
    error_text = serializers.CharField(
        required=False, help_text="Phrase contained in the error message"
    )
    max_age_days = serializers.IntegerField(
        required=False,
        min_value=1,
        help_text="Published more than this many days ago",
    )


class DownloadListQueueDeleteQuerySerializer(serializers.Serializer):
    """serialize bulk delete download queue query string"""

    filter = serializers.ChoiceField(choices=["pending", "ignore"])
    channel = serializers.CharField(required=False, help_text="channel ID")
    vid_type = serializers.ChoiceField(
        choices=VideoTypeEnum.values_known(), required=False
    )
    error = serializers.BooleanField(required=False, allow_null=True)
    error_text = serializers.CharField(
        required=False, help_text="Phrase contained in the error message"
    )
    max_age_days = serializers.IntegerField(
        required=False,
        min_value=1,
        help_text="Published more than this many days ago",
    )


class AddDownloadItemSerializer(serializers.Serializer):
    """serialize single item to add"""

    youtube_id = serializers.CharField()
    status = serializers.ChoiceField(choices=["pending", "ignore-force"])


class AddToDownloadListSerializer(serializers.Serializer):
    """serialize add to download queue data"""

    data = AddDownloadItemSerializer(many=True)


class AddToDownloadQuerySerializer(serializers.Serializer):
    """add to queue query serializer"""

    autostart = serializers.BooleanField(required=False)
    flat = serializers.BooleanField(required=False)
    force = serializers.BooleanField(required=False)


class BulkUpdateDowloadQuerySerializer(serializers.Serializer):
    """serialize bulk update query"""

    filter = serializers.ChoiceField(choices=["pending", "ignore", "priority"])
    channel = serializers.CharField(required=False)
    vid_type = serializers.ChoiceField(
        choices=VideoTypeEnum.values_known(), required=False
    )
    error = serializers.BooleanField(required=False, allow_null=True)
    error_text = serializers.CharField(
        required=False, help_text="Phrase contained in the error message"
    )
    max_age_days = serializers.IntegerField(
        required=False,
        min_value=1,
        help_text="Published more than this many days ago",
    )


class BulkUpdateDowloadDataSerializer(serializers.Serializer):
    """serialize data"""

    status = serializers.ChoiceField(
        choices=["pending", "ignore", "priority", "clear_error"]
    )


class DownloadQueueItemUpdateSerializer(serializers.Serializer):
    """update single download queue item"""

    status = serializers.ChoiceField(
        choices=["pending", "ignore", "ignore-force", "priority"]
    )


class ExtractionItemSerializer(serializers.Serializer):
    """serialize extraction queue item"""

    id = serializers.CharField()
    youtube_id = serializers.CharField()
    item_type = serializers.ChoiceField(
        choices=["video", "channel", "playlist"]
    )
    vid_type = serializers.CharField(required=False, allow_null=True)
    limit = serializers.IntegerField(required=False, allow_null=True)
    status = serializers.ChoiceField(
        choices=["pending", "extracting", "failed"]
    )
    message = serializers.CharField(required=False, allow_null=True)
    target_status = serializers.CharField()
    auto_start = serializers.BooleanField()
    flat = serializers.BooleanField()
    force = serializers.BooleanField()
    timestamp = serializers.IntegerField()
    _index = serializers.CharField(required=False)
    _score = serializers.IntegerField(required=False)


class ExtractionListSerializer(serializers.Serializer):
    """serialize extraction queue list"""

    data = ExtractionItemSerializer(many=True)
    paginate = PaginationSerializer()


class ExtractionListQuerySerializer(
    ValidateUnknownFieldsMixin, serializers.Serializer
):
    """serialize query params for extraction list"""

    filter = serializers.ChoiceField(
        choices=["pending", "extracting", "failed"], required=False
    )
    item_type = serializers.ChoiceField(
        choices=["video", "channel", "playlist"], required=False
    )
    page = serializers.IntegerField(required=False)
    q = serializers.CharField(required=False, help_text="Search Query")


class ExtractionListQueueDeleteQuerySerializer(serializers.Serializer):
    """serialize bulk delete extraction queue query string"""

    filter = serializers.ChoiceField(
        choices=["pending", "extracting", "failed"]
    )
    item_type = serializers.ChoiceField(
        choices=["video", "channel", "playlist"], required=False
    )


class ExtractionBulkQuerySerializer(serializers.Serializer):
    """serialize bulk update query"""

    filter = serializers.ChoiceField(
        choices=["pending", "extracting", "failed"]
    )
    item_type = serializers.ChoiceField(
        choices=["video", "channel", "playlist"], required=False
    )
    error = serializers.BooleanField(required=False, allow_null=True)


class ExtractionBulkDataSerializer(serializers.Serializer):
    """serialize data, retry reuses the clear_error convention"""

    status = serializers.ChoiceField(choices=["clear_error"])


class DownloadAggBucketSerializer(serializers.Serializer):
    """serialize bucket"""

    key = serializers.ListField(child=serializers.CharField())
    key_as_string = serializers.CharField()
    doc_count = serializers.IntegerField()


class DownloadAggsSerializer(serializers.Serializer):
    """serialize download channel bucket aggregations"""

    doc_count_error_upper_bound = serializers.IntegerField()
    sum_other_doc_count = serializers.IntegerField()
    buckets = DownloadAggBucketSerializer(many=True)
