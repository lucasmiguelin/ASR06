# Copyright (c) ZeroC, Inc.

# slice2py version 3.8.3

from __future__ import annotations
import IcePy

from Demo.Printer_forward import _Demo_PrinterPrx_t

from Ice.Object import Object

from Ice.ObjectPrx import ObjectPrx
from Ice.ObjectPrx import checkedCast
from Ice.ObjectPrx import checkedCastAsync
from Ice.ObjectPrx import uncheckedCast

from Ice.OperationMode import OperationMode

from abc import ABC
from abc import abstractmethod

from typing import TYPE_CHECKING
from typing import overload

if TYPE_CHECKING:
    from Ice.Current import Current
    from collections.abc import Awaitable
    from collections.abc import Sequence


class PrinterPrx(ObjectPrx):
    """
    Notes
    -----
        The Slice compiler generated this proxy class from Slice interface ``::Demo::Printer``.
    """

    def printString(self, s: str, context: dict[str, str] | None = None) -> str:
        return Printer._op_printString.invoke(self, ((s, ), context))

    def printStringAsync(self, s: str, context: dict[str, str] | None = None) -> Awaitable[str]:
        return Printer._op_printString.invokeAsync(self, ((s, ), context))

    def toUpper(self, s: str, context: dict[str, str] | None = None) -> str:
        return Printer._op_toUpper.invoke(self, ((s, ), context))

    def toUpperAsync(self, s: str, context: dict[str, str] | None = None) -> Awaitable[str]:
        return Printer._op_toUpper.invokeAsync(self, ((s, ), context))

    def countWords(self, s: str, context: dict[str, str] | None = None) -> int:
        return Printer._op_countWords.invoke(self, ((s, ), context))

    def countWordsAsync(self, s: str, context: dict[str, str] | None = None) -> Awaitable[int]:
        return Printer._op_countWords.invokeAsync(self, ((s, ), context))

    def sum(self, a: int, b: int, context: dict[str, str] | None = None) -> int:
        return Printer._op_sum.invoke(self, ((a, b), context))

    def sumAsync(self, a: int, b: int, context: dict[str, str] | None = None) -> Awaitable[int]:
        return Printer._op_sum.invokeAsync(self, ((a, b), context))

    @staticmethod
    def checkedCast(
        proxy: ObjectPrx | None,
        facet: str | None = None,
        context: dict[str, str] | None = None
    ) -> PrinterPrx | None:
        return checkedCast(PrinterPrx, proxy, facet, context)

    @staticmethod
    def checkedCastAsync(
        proxy: ObjectPrx | None,
        facet: str | None = None,
        context: dict[str, str] | None = None
    ) -> Awaitable[PrinterPrx | None ]:
        return checkedCastAsync(PrinterPrx, proxy, facet, context)

    @overload
    @staticmethod
    def uncheckedCast(proxy: ObjectPrx, facet: str | None = None) -> PrinterPrx:
        ...

    @overload
    @staticmethod
    def uncheckedCast(proxy: None, facet: str | None = None) -> None:
        ...

    @staticmethod
    def uncheckedCast(proxy: ObjectPrx | None, facet: str | None = None) -> PrinterPrx | None:
        return uncheckedCast(PrinterPrx, proxy, facet)

    @staticmethod
    def ice_staticId() -> str:
        return "::Demo::Printer"

IcePy.defineProxy("::Demo::Printer", PrinterPrx)

class Printer(Object, ABC):
    """
    Notes
    -----
        The Slice compiler generated this skeleton class from Slice interface ``::Demo::Printer``.
    """

    _ice_ids: Sequence[str] = ("::Demo::Printer", "::Ice::Object", )
    _op_printString: IcePy.Operation
    _op_toUpper: IcePy.Operation
    _op_countWords: IcePy.Operation
    _op_sum: IcePy.Operation

    @staticmethod
    def ice_staticId() -> str:
        return "::Demo::Printer"

    @abstractmethod
    def printString(self, s: str, current: Current) -> str | Awaitable[str]:
        pass

    @abstractmethod
    def toUpper(self, s: str, current: Current) -> str | Awaitable[str]:
        pass

    @abstractmethod
    def countWords(self, s: str, current: Current) -> int | Awaitable[int]:
        pass

    @abstractmethod
    def sum(self, a: int, b: int, current: Current) -> int | Awaitable[int]:
        pass

Printer._op_printString = IcePy.Operation(
    "printString",
    "printString",
    OperationMode.Normal,
    None,
    (),
    (((), IcePy._t_string, False, 0),),
    (),
    ((), IcePy._t_string, False, 0),
    (),
    False)

Printer._op_toUpper = IcePy.Operation(
    "toUpper",
    "toUpper",
    OperationMode.Normal,
    None,
    (),
    (((), IcePy._t_string, False, 0),),
    (),
    ((), IcePy._t_string, False, 0),
    (),
    False)

Printer._op_countWords = IcePy.Operation(
    "countWords",
    "countWords",
    OperationMode.Normal,
    None,
    (),
    (((), IcePy._t_string, False, 0),),
    (),
    ((), IcePy._t_int, False, 0),
    (),
    False)

Printer._op_sum = IcePy.Operation(
    "sum",
    "sum",
    OperationMode.Normal,
    None,
    (),
    (((), IcePy._t_int, False, 0), ((), IcePy._t_int, False, 0)),
    (),
    ((), IcePy._t_int, False, 0),
    (),
    False)

__all__ = ["Printer", "PrinterPrx", "_Demo_PrinterPrx_t"]
