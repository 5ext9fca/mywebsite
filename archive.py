from pathlib import Path
from collections import namedtuple
from collections.abc import Iterable
from abc import ABC, abstractmethod

PathInfo = namedtuple('PathInfo', ['name', 'type', 'size'])

class Archive(ABC):

    @abstractmethod
    def __init__(self, path: Path):
        raise NotImplementedError

    @abstractmethod
    def size(self) -> int:
        raise NotImplementedError
    
    def repr(self) -> Iterable[PathInfo]:
        raise NotImplementedError
    
    @abstractmethod
    def walk(self) -> Iterable[PathInfo]:
        raise NotImplementedError

class File(Archive):
    
    def __init__(self, path: Path):
        self.path = path
        self.type = 'file'
    
    def size(self) -> int:
        return self.path.stat().st_size
    
    def repr(self, indent: int = 0) -> Iterable[PathInfo]:
        if indent < 2:
            yield PathInfo(self.path.name, self.type, self.size())
    
    def walk(self) -> Iterable[PathInfo]:
        yield PathInfo(self.path.name, self.type, self.size())

class Folder(Archive):
    
    def __init__(self, path: Path):
        self.path = path
        self.type = 'folder'
        self.subpaths = []
        self.__post_init__()
    
    def size(self) -> int:
        return sum(subpath.size() for subpath in self.subpaths)
    
    def repr(self, indent: int = 0) -> Iterable[PathInfo]:
        if indent > 0:
            yield PathInfo(self.path.name, self.type, self.size())
        if indent < 2:
            for subpath in self.subpaths:
                yield from subpath.repr(indent + 1)
    
    def walk(self) -> Iterable[PathInfo]:
        yield PathInfo(self.path.name, self.type, self.size())
        for subpaths in self.subpaths:
            yield from subpaths.walk()

    def __post_init__(self):
        for path in self.path.iterdir():
            if path.name.startswith('.'):
                continue
            if path.is_dir():
                self.subpaths.append(Folder(path))
            if path.is_file():
                self.subpaths.append(File(path))

def main():
    print('repr:')
    for path in Folder(Path('archive')).repr():
        print(path)
    print('walk:')
    for path in Folder(Path('archive')).walk():
        print(path)
    
if __name__ == '__main__':
    main()