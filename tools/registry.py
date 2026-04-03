"""Central tool registry."""

from tools.calculator.age import AgeCalculatorTool
from tools.calculator.basic import BasicCalculatorTool
from tools.calculator.bmi import BMITool
from tools.calculator.percentage import PercentageCalculatorTool
from tools.calculator.scientific import ScientificCalculatorTool
from tools.converter.common import UnitConverterTool
from tools.converter.length import LengthConverterTool
from tools.converter.number_system import NumberSystemConverterTool
from tools.converter.temperature import TemperatureConverterTool
from tools.converter.weight import WeightConverterTool
from tools.developer.base64_tool import Base64Tool
from tools.developer.color_picker import ColorPickerTool
from tools.developer.hash_generator import HashGeneratorTool
from tools.developer.json_viewer import JSONViewerTool
from tools.file.file_renamer import FileRenamerTool
from tools.file.folder_size import FolderSizeTool
from tools.file.zip_tool import ZipTool
from tools.image.image_converter import ImageConverterTool
from tools.image.image_resizer import ImageResizerTool
from tools.image.screenshot_ui import ScreenshotUITool
from tools.student.attendance import AttendanceTool
from tools.student.exam_timer import ExamTimerTool
from tools.student.gpa import GPATool
from tools.student.notes_manager import NotesManagerTool
from tools.text.case_converter import CaseConverterTool
from tools.text.notepad import NotepadTool
from tools.text.password_generator import PasswordGeneratorTool
from tools.text.text_to_speech import TextToSpeechTool
from tools.text.word_counter import WordCounterTool
from tools.utility.alarm import AlarmTool
from tools.utility.calendar import CalendarTool
from tools.utility.stopwatch import StopwatchTool
from tools.utility.timer import TimerTool
from tools.utility.todo import TodoTool

TOOLS = [
    ("🧮", "Basic Calculator", "Calculator", BasicCalculatorTool),
    ("📐", "Scientific Calculator", "Calculator", ScientificCalculatorTool),
    ("%", "Percentage Calculator", "Calculator", PercentageCalculatorTool),
    ("🎂", "Age Calculator", "Calculator", AgeCalculatorTool),
    ("⚖️", "BMI Calculator", "Calculator", BMITool),
    ("🔁", "Unit Converter", "Converter", UnitConverterTool),
    ("📏", "Length Converter", "Converter", LengthConverterTool),
    ("🏋️", "Weight Converter", "Converter", WeightConverterTool),
    ("🌡️", "Temperature Converter", "Converter", TemperatureConverterTool),
    ("🔢", "Number System Converter", "Converter", NumberSystemConverterTool),
    ("📝", "Notepad", "Text", NotepadTool),
    ("🔤", "Word Counter", "Text", WordCounterTool),
    ("Aa", "Case Converter", "Text", CaseConverterTool),
    ("🔐", "Password Generator", "Text", PasswordGeneratorTool),
    ("🔊", "Text to Speech", "Text", TextToSpeechTool),
    ("⏱️", "Stopwatch", "Utility", StopwatchTool),
    ("⏲️", "Timer", "Utility", TimerTool),
    ("⏰", "Alarm UI", "Utility", AlarmTool),
    ("✅", "To-do List", "Utility", TodoTool),
    ("📅", "Calendar", "Utility", CalendarTool),
    ("🎓", "GPA Calculator", "Student", GPATool),
    ("📊", "Attendance Calculator", "Student", AttendanceTool),
    ("🧪", "Exam Timer", "Student", ExamTimerTool),
    ("📒", "Notes Manager", "Student", NotesManagerTool),
    ("📂", "File Renamer", "File", FileRenamerTool),
    ("📦", "Folder Size Checker", "File", FolderSizeTool),
    ("🗜️", "Zip / Unzip Tool", "File", ZipTool),
    ("{ }", "JSON Viewer", "Developer", JSONViewerTool),
    ("64", "Base64 Encoder/Decoder", "Developer", Base64Tool),
    ("🎨", "Color Picker", "Developer", ColorPickerTool),
    ("#", "Hash Generator", "Developer", HashGeneratorTool),
    ("🖼️", "Image Resizer", "Image", ImageResizerTool),
    ("🔄", "Image Converter", "Image", ImageConverterTool),
    ("📸", "Screenshot Tool UI", "Image", ScreenshotUITool),
]
