import json
import os

class Entry:
    def __init__(self, title, entries=None, parent=None):
        if entries is None:
            entries = []
        self.title = title
        self.entries = entries
        self.parent = parent

    def __str__(self):
        return self.title

    def add_entry(self, entry):
        self.entries.append(entry)
        entry.parent = self

    def print_entries(self, indent=0):
        print_with_indent(self, indent)
        for entry in self.entries:
            entry.print_entries(indent + 1)

    def json(self):
        return {
            'title': self.title,
            'entries': [entry.json() for entry in self.entries]
        }

    @classmethod
    def from_json(cls, value):
        entry = cls(value['title'])
        for item in value.get('entries', []):
            entry.add_entry(cls.from_json(item))
        return entry

    def save(self, path):
        long_path = os.path.join(path, f'{self.title}.json')
        with open(long_path, 'w', encoding='utf-8') as file:
            json.dump(self.json(), file)

    @classmethod
    def load(cls, filename):
        with open(filename, 'r', encoding='utf-8') as file:
            return cls.from_json(json.load(file))


def print_with_indent(value, indent=0):
    print('\t' * indent + str(value))


class EntryManager:

    def __init__(self, data_path):
        self.entries = []
        self.data_path = data_path

    def save(self):
        for entry in self.entries:
            entry.save(self.data_path)

    def load(self):
        for filename in os.listdir(self.data_path):
            if filename.endswith('.json'):
                entry = Entry.load(os.path.join(self.data_path, filename))
                self.entries.append(entry)