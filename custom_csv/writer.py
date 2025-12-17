class CustomCsvWriter:
    def __init__(self, file_path, delimiter=","):
        self.file = open(file_path, "w", encoding="utf-8", newline="")
        self.delimiter = delimiter

    def _needs_quotes(self, field):
        return any(c in field for c in ['"', self.delimiter, '\n'])

    def _escape_field(self, field):
        if '"' in field:
            field = field.replace('"', '""')
        if self._needs_quotes(field):
            field = f'"{field}"'
        return field

    def write_rows(self, rows):
        for row in rows:
            escaped = [self._escape_field(str(field)) for field in row]
            line = self.delimiter.join(escaped)
            self.file.write(line + "\n")

    def close(self):
        self.file.close()