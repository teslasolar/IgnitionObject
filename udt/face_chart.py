# face_chart.py - Face 3: Chart Palette
# The memory. Data in context of TIME.
# Jython 2.7 | Konomi Standard

from udt.base_face import BaseFace

class ChartFace(BaseFace):
    FACE_ID = 3
    PALETTE_NAME = "chart"
    DESCRIPTION = "Components that PLOT data over time"

    def _init_components(self):
        self.components = [
            {
                "type": "ia.chart.timeseries",
                "name": "Time Series",
                "desc": "Tag history over time - the king",
                "tag_path": self.tag_path,
                "aggregate": "Average",
                "sample_size": 500,
            },
            {
                "type": "ia.chart.xy",
                "name": "XY Plot",
                "desc": "Scatter/line any X vs Y",
                "tag_path": self.tag_path,
                "aggregate": "None",
                "sample_size": 200,
            },
            {
                "type": "ia.chart.bar",
                "name": "Bar Chart",
                "desc": "Categorical comparison",
                "tag_path": self.tag_path,
                "aggregate": "Sum",
                "sample_size": 50,
            },
            {
                "type": "ia.chart.status",
                "name": "Status Chart",
                "desc": "State timeline on/off/fault",
                "tag_path": self.tag_path,
                "aggregate": "None",
                "sample_size": 1000,
            },
            {
                "type": "ia.chart.power",
                "name": "Power Chart",
                "desc": "Runtime-configurable trend",
                "tag_path": self.tag_path,
                "aggregate": "MinMax",
                "sample_size": 500,
            },
        ]
