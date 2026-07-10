from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class BacterieRequest(_message.Message):
    __slots__ = ("volume", "etat", "last_update")
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    ETAT_FIELD_NUMBER: _ClassVar[int]
    LAST_UPDATE_FIELD_NUMBER: _ClassVar[int]
    volume: float
    etat: str
    last_update: int
    def __init__(self, volume: _Optional[float] = ..., etat: _Optional[str] = ..., last_update: _Optional[int] = ...) -> None: ...

class BacterieResponse(_message.Message):
    __slots__ = ("volume", "etat", "etats_joignables", "last_update")
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    ETAT_FIELD_NUMBER: _ClassVar[int]
    ETATS_JOIGNABLES_FIELD_NUMBER: _ClassVar[int]
    LAST_UPDATE_FIELD_NUMBER: _ClassVar[int]
    volume: float
    etat: str
    etats_joignables: _containers.RepeatedScalarFieldContainer[str]
    last_update: int
    def __init__(self, volume: _Optional[float] = ..., etat: _Optional[str] = ..., etats_joignables: _Optional[_Iterable[str]] = ..., last_update: _Optional[int] = ...) -> None: ...
