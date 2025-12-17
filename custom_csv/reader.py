class CustomCsvReader:
    def __init__(self, file_path, delimiter=","):
        self.file = open(file_path, "r", encoding="utf-8")
        self.delimiter = delimiter
        self.buffer = ""
        self.eof = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.eof:
            raise StopIteration

        row = []
        field = []
        inside_quotes = False

        while True:
            char = self.file.read(1)

            if char == "":
                self.eof = True
                break

            if char == '"':
                next_char = self.file.read(1)
                if inside_quotes and next_char == '"':
                    field.append('"')
                else:
                    inside_quotes = not inside_quotes
                    self.file.seek(self.file.tell() - 1)

            elif char == self.delimiter and not inside_quotes:
                row.append("".join(field))
                field = []

            elif char == "\n" and not inside_quotes:
                row.append("".join(field))
                return row

            else:
                field.append(char)

        if field or row:
            row.append("".join(field))
            return row

        self.file.close()
        raise StopIteration