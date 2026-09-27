import logging

from dify_plugin import ModelProvider
from dify_plugin.entities.model import ModelType
from dify_plugin.errors.model import CredentialsValidateFailedError

logger = logging.getLogger(__name__)


class ForgeProvider(ModelProvider):
    def validate_provider_credentials(self, credentials: dict) -> None:
        try:
            model_instance = self.get_model_instance(ModelType.TEXT_EMBEDDING)
            model_instance.validate_credentials(model="turbo", credentials=credentials)
        except CredentialsValidateFailedError:
            raise
        except Exception:
            logger.exception("Forge credentials validation failed")
            raise
