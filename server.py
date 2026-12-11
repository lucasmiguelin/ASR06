import sys, Ice
import Demo

class PrinterI(Demo.Printer):
    def printString(self, s, current=None):
        print(s)
        return s + "*"

    def toUpper(self, s, current=None):
        print("toUpper:", s)
        return s.upper()

    def countWords(self, s, current=None):
        print("countWords:", s)
        return len(s.split())

    def sum(self, a, b, current=None):
        print("sum:", a, b)
        return a + b

communicator = Ice.initialize(sys.argv)

adapter = communicator.createObjectAdapterWithEndpoints("SimpleAdapter", "default -p 5678")
object = PrinterI()
adapter.add(object, Ice.Identity("SimplePrinter"))
adapter.activate()

communicator.waitForShutdown()
