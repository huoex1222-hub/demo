class ResumeCliError(Exception):
    pass


class PDFParserError(ResumeCliError):
    pass


class FileError(ResumeCliError):
    pass


class AIClientError(ResumeCliError):
    pass
