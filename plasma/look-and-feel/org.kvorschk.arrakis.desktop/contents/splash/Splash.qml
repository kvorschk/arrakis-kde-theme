/*
    Arrakis splash screen for KDE Plasma
    Based on Breeze's Splash.qml (SPDX-FileCopyrightText: 2014 Marco Martin)
    SPDX-License-Identifier: GPL-2.0-or-later
*/

import QtQuick
import org.kde.kirigami as Kirigami

Rectangle {
    id: root
    color: "#0b0706"

    property int stage

    onStageChanged: {
        if (stage == 2) {
            introAnimation.target = content;
            introAnimation.from = 0;
            introAnimation.to = 1;
            introAnimation.running = true;
        } else if (stage == 5) {
            introAnimation.target = busyIndicator;
            introAnimation.from = 1;
            introAnimation.to = 0;
            introAnimation.running = true;
        }
    }

    Image {
        anchors.fill: parent
        source: "images/arrakis-sky.svg"
        fillMode: Image.PreserveAspectCrop
        asynchronous: true
        smooth: true
    }

    Item {
        id: content
        anchors.fill: parent
        opacity: 0

        Column {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -Kirigami.Units.gridUnit * 2
            spacing: Kirigami.Units.largeSpacing

            Text {
                anchors.horizontalCenter: parent.horizontalCenter
                text: "ARRAKIS"
                color: "#f7c56f"
                font.family: "Noto Serif"
                font.pixelSize: Math.round(Kirigami.Units.gridUnit * 4.4)
                font.weight: Font.Medium
                font.letterSpacing: Kirigami.Units.gridUnit * 1.1
                font.styleName: "Raised"
                Accessible.name: text
                Accessible.role: Accessible.StaticText
                textFormat: Text.PlainText
            }

            Rectangle {
                anchors.horizontalCenter: parent.horizontalCenter
                width: Kirigami.Units.gridUnit * 8
                height: 2
                color: "#ee9b52"
                opacity: 0.65
            }

            Text {
                anchors.horizontalCenter: parent.horizontalCenter
                text: "SPICE · SAND · SHADOW"
                color: "#d8c4a8"
                font.family: "Noto Sans"
                font.pixelSize: Math.max(10, Math.round(Kirigami.Units.gridUnit * 0.85))
                font.letterSpacing: Kirigami.Units.gridUnit * 0.42
                Accessible.name: text
                Accessible.role: Accessible.StaticText
                textFormat: Text.PlainText
            }
        }

        Image {
            id: busyIndicator
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.verticalCenter
            anchors.topMargin: Kirigami.Units.gridUnit * 4.5
            source: "images/busywidget.svg"
            sourceSize.height: Kirigami.Units.gridUnit * 3.0
            sourceSize.width: Kirigami.Units.gridUnit * 3.0
            asynchronous: true
            RotationAnimator on rotation {
                from: 0
                to: 360
                duration: 2200
                loops: Animation.Infinite
                running: Kirigami.Units.longDuration > 1
            }
        }

        Text {
            anchors {
                bottom: parent.bottom
                horizontalCenter: parent.horizontalCenter
                bottomMargin: Kirigami.Units.gridUnit
            }
            text: "KDE Plasma"
            color: "#978370"
            font.family: "Noto Sans"
            font.pixelSize: Math.max(9, Math.round(Kirigami.Units.gridUnit * 0.8))
            opacity: 0.8
            Accessible.name: text
            Accessible.role: Accessible.StaticText
            textFormat: Text.PlainText
        }
    }

    OpacityAnimator {
        id: introAnimation
        running: false
        target: content
        from: 0
        to: 1
        duration: Kirigami.Units.veryLongDuration * 2
        easing.type: Easing.InOutQuad
    }
}
