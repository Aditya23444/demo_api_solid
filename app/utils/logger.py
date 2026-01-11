"""Logging service and interface."""

import logging
from abc import ABC, abstractmethod
from typing import Any


class ILogger(ABC):
    """Logger interface."""

    @abstractmethod
    def info(self, message: str, **kwargs) -> None:
        raise NotImplementedError

    @abstractmethod
    def error(self, message: str, **kwargs) -> None:
        raise NotImplementedError

    @abstractmethod
    def warning(self, message: str, **kwargs) -> None:
        raise NotImplementedError

    @abstractmethod
    def debug(self, message: str, **kwargs) -> None:
        raise NotImplementedError


class LoggerService(ILogger):
    """Default logger implementation using Python logging."""

    def __init__(self, name: str = __name__):
        self._logger = logging.getLogger(name)
        # Set up logging if not already configured
        if not self._logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )
            handler.setFormatter(formatter)
            self._logger.addHandler(handler)
            self._logger.setLevel(logging.INFO)

    def info(self, message: str, **kwargs) -> None:
        self._logger.info(message, extra=kwargs)

    def error(self, message: str, **kwargs) -> None:
        self._logger.error(message, extra=kwargs)

    def warning(self, message: str, **kwargs) -> None:
        self._logger.warning(message, extra=kwargs)

    def debug(self, message: str, **kwargs) -> None:
        self._logger.debug(message, extra=kwargs)


__all__ = ["ILogger", "LoggerService"]
