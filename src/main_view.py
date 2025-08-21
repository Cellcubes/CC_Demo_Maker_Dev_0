from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPixmap, QIcon
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QMainWindow,
    QComboBox,
    QPushButton,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
    QSpinBox,
    QFrame,
    QCheckBox,
    QGroupBox,
    QRadioButton,
    QScrollArea,
    QSizePolicy
)
'''
rcc -g python .\resource\rcc.qrc -o rcc.py
'''
# from . import rcc
from src import rcc

class MainView(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Demo Maker')
        self.setWindowIcon(QIcon(':/logo.ico'))

        # self.setWindowIcon(QIcon('../../resource/logo.ico'))

        _lbl_logo = QLabel()
        _pixmap_logo = QPixmap(':/cellcubes_001.png').scaledToHeight(600)
        _lbl_logo.setPixmap(_pixmap_logo)

        vbox = QVBoxLayout()
        self.mdV = monitor_detect_view(self.controller)
        self.mdV.setMaximumHeight(150)
        self.mV = monitor_view(self.controller)
        self.mV.setMaximumHeight(250)
        self.cV = control_view(self.controller)


        vbox.addWidget(self.mdV)
        vbox.addWidget(QHLine())
        vbox.addWidget(self.mV)
        # vbox.addWidget(QHLine())
        # vbox.addWidget(self.cV)
        vbox.setContentsMargins(0,0,0,0)

        wgt_vbox = QWidget()
        wgt_vbox.setLayout(vbox)

        hbox = QHBoxLayout()
        hbox.addWidget(_lbl_logo)
        hbox.addWidget(wgt_vbox)

        widget = QWidget()
        widget.setLayout(hbox)

        self.setCentralWidget(widget)
        self.setGeometry(200, 200, 400, 300)

    def closeEvent(self, e):
        self.controller.ClosedWindow()

    def update_monitor_detect_view(self, monitor_list):
        self.mdV.update_monitor_detect_view(monitor_list)
    
    def update_gray_stack(self, slist):
        self.sV.update_gray_stack(slist)

class monitor_detect_view(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()
    
    def initUI(self):
        _vbox = QVBoxLayout()
        _vbox.addWidget(self.monitor_detect_bar())

        self.setLayout(_vbox)

    def monitor_detect_bar(self):
        _lbl_monitor_detect = QLabel("Monitor Select")
        self.cmb_monitor_detect = QComboBox(self)
        self.cmb_monitor_detect.activated[int].connect(self.on_cmb_monitor_detect_activated)
        self.cmb_monitor_detect.setMaximumHeight(40)

        _btn_monitor_detect = QPushButton("Search")
        _btn_monitor_detect.clicked.connect(self.on_btn_monitor_detect_clicked)
        _btn_monitor_detect.setMaximumHeight(40)
        _btn_monitor_detect.setMaximumWidth(100)

        _MD_h_layout = QHBoxLayout()
        _MD_h_layout.addWidget(self.cmb_monitor_detect)
        _MD_h_layout.addWidget(_btn_monitor_detect)
        
        _wgt_MD_h_layout = QWidget()
        _wgt_MD_h_layout.setLayout(_MD_h_layout)
        
        _MD_layout = QVBoxLayout()
        _MD_layout.addWidget(_lbl_monitor_detect)
        _MD_layout.addWidget(_wgt_MD_h_layout)
        _MD_layout.setContentsMargins(0, 0, 0, 0)
        _MD_layout.setSpacing(0)

        _wgt_MD_layout = QWidget()
        _wgt_MD_layout.setLayout(_MD_layout)

        return _wgt_MD_layout

    def on_cmb_monitor_detect_activated(self, index):
        self.controller.on_cmb_monitor_detect_activated(index)
    
    def on_btn_monitor_detect_clicked(self):
        self.controller.on_btn_monitor_detect_clicked()

    def update_monitor_detect_view(self, monitor_list):
        self.cmb_monitor_detect.clear()
        print(monitor_list)
        for i in range(len(monitor_list)):
            self.cmb_monitor_detect.addItem(monitor_list[i][1].lstrip("\\\\.\\"), userData=i)


class monitor_view(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()

    def initUI(self):
        _vbox = QVBoxLayout()
        _vbox.addWidget(self.monitor_bar())

        self.setLayout(_vbox)

    def monitor_bar(self):
        _lbl_monitor = QLabel("Monitor")

        _lbl_resolution = QLabel("Resolution \t X:")
        self.resolution_x = QSpinBox()
        self.resolution_x.setAlignment(Qt.AlignCenter)
        self.resolution_x.setRange(1, 10000)
        self.resolution_x.setValue(1920)
        self.resolution_x.setSingleStep(1)
        self.resolution_x.setSuffix("px")
        self.resolution_x.valueChanged.connect(self.on_resolution_x_valueChanged)
        
        _lbl_resolution_y = QLabel("\t Y:")
        self.resolution_y = QSpinBox()
        self.resolution_y.setAlignment(Qt.AlignCenter)
        self.resolution_y.setRange(1, 10000)
        self.resolution_y.setValue(1080)
        self.resolution_y.setSingleStep(1)
        self.resolution_y.setSuffix("px")
        self.resolution_y.valueChanged.connect(self.on_resolution_y_valueChanged)

        _h_layout = QHBoxLayout()
        _h_layout.addWidget(_lbl_resolution)
        _h_layout.addWidget(self.resolution_x)
        _h_layout.addWidget(_lbl_resolution_y)
        _h_layout.addWidget(self.resolution_y)

        _wgt_h_layout = QWidget()
        _wgt_h_layout.setLayout(_h_layout)

        _v_layout = QVBoxLayout()
        _v_layout.addWidget(_lbl_monitor)
        _v_layout.addWidget(_wgt_h_layout)

        _wgt_v_layout = QWidget()
        _wgt_v_layout.setLayout(_v_layout)

        return _wgt_v_layout
    
    def on_resolution_x_valueChanged(self, value):
        self.controller.on_resolution_x_valueChanged(value)
    
    def on_resolution_y_valueChanged(self, value):
        self.controller.on_resolution_y_valueChanged(value)

class control_view(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()

    def initUI(self):
        _vbox = QVBoxLayout()
        _vbox.addWidget(self.option_bar())
        _vbox.setContentsMargins(0,0,0,0)
        _vbox.setSpacing(0)

        self.setLayout(_vbox)

    def option_bar(self):
        _lbl_control = QLabel("Control")

        _btn_play = QPushButton("Play")
        _btn_play.clicked.connect(self.on_btn_play_clicked)
        _btn_pause = QPushButton("Pause")
        _btn_pause.clicked.connect(self.on_btn_pause_clicked)

        _h_layout_0 = QHBoxLayout()
        _h_layout_0.addWidget(_btn_play)
        _h_layout_0.addWidget(_btn_pause)
        _wgt_h_layout_0 = QWidget()
        _wgt_h_layout_0.setLayout(_h_layout_0)

        _lbl_sec = QLabel("Sec")
        _sb_sec = QSpinBox()
        _sb_sec.valueChanged.connect(self.on_sec_valueChanged)

        _h_layout_1 = QHBoxLayout()
        _h_layout_1.addWidget(_lbl_sec)
        _h_layout_1.addWidget(_sb_sec)
        _wgt_h_layout_1 = QWidget()
        _wgt_h_layout_1.setLayout(_h_layout_1)

        _lbl_mode = QLabel("Mode")
        self.lbl_mode_state = QLabel("")

        _h_layout_2 = QHBoxLayout()
        _h_layout_2.addWidget(_lbl_mode)
        _h_layout_2.addWidget(self.lbl_mode_state)
        _wgt_h_layout_2 = QWidget()
        _wgt_h_layout_2.setLayout(_h_layout_2)

        _v_layout = QVBoxLayout()
        _v_layout.addWidget(_lbl_control)
        _v_layout.addWidget(_wgt_h_layout_0)
        _v_layout.addWidget(_wgt_h_layout_1)
        _v_layout.addWidget(_wgt_h_layout_2)

        _wgt_v_layout = QWidget()
        _wgt_v_layout.setLayout(_v_layout)

        return _wgt_v_layout
    
    def on_btn_play_clicked(self):
        self.controller.on_btn_play_clicked()
    
    def on_btn_pause_clicked(self):
        self.controller.on_btn_pause_clicked()
    
    def on_sec_valueChanged(self, value):
        self.controller.on_sec_valueChanged(value)

class QHLine(QFrame):
    def __init__(self):
        super(QHLine, self).__init__()
        self.setFrameShape(QFrame.HLine)
        self.setFrameShadow(QFrame.Sunken)
        self.setContentsMargins(0,0,0,0)
        self.setMaximumHeight(30)

class QVLine(QFrame):
    def __init__(self):
        super(QVLine, self).__init__()
        self.setFrameShape(QFrame.VLine)
        self.setFrameShadow(QFrame.Sunken)
        self.setContentsMargins(0, 0, 0, 0)