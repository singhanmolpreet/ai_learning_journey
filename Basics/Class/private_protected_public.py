class Super:
    publicData = "Public Data Member"
    _protectedData = "Protected Data Member"                      # Protected with _
    __privateData = "Private Data Member"                         # Private with __

    def accessPrivateMembers(self):
        print("Accessing inside class:", self.__privateData)


class Sub(Super):
    def accessProtectedMembers(self):
        print("Accessing inside subclass:", self._protectedData)

obj = Sub()

print(obj.publicData)
print(obj._protectedData)
obj.accessPrivateMembers()
print(obj._Super__privateData)

# publicData is accessed directly using obj.publicData.
# _protectedData is accessed using obj._protectedData (allowed but discouraged by convention).
# __privateData is accessed inside the class using self.__privateData.
# Outside the class, private data is accessed using name mangling: obj._Super__privateData.
