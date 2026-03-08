import sys
from PyQt6 import uic
from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from db_connect import db, cursor

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('gdgui.ui', self)
        self.id = 0

        self.tb_game.setColumnWidth(0, 50)
        self.tb_game.setColumnWidth(1, 320)
        self.tb_game.setColumnWidth(2, 240)
        self.tb_game.setColumnWidth(3, 80)
        self.tb_game.setColumnWidth(4, 81)
        self.tb_game.setColumnWidth(5, 69)

        self.show_all_games()
        self.btn_search.clicked.connect(self.search_game)
        self.btn_add.clicked.connect(self.insert_game)
        self.btn_update.clicked.connect(self.update_game)
        self.btn_delete.clicked.connect(self.delete_game)
        self.btn_clear.clicked.connect(self.clear)
        self.tb_game.cellClicked.connect(self.selected_row)



    def insert_game(self):
        name = self.txt_name.text()
        developer = self.txt_developer.text()
        year = (self.txt_year.text())
        price = (self.txt_price.text())
        amount = (self.txt_amount.text())

        sql = "insert into game(name, developer, year, price, amount) values(?, ?, ?, ?, ?)"
        values = (name, developer, year, price, amount)

        rs = cursor.execute(sql, values)
        db.commit()
        if rs.rowcount>0:
            QMessageBox.information(self, 
                                    "Information", 
                                    "Game inserted")
            self.show_all_games()
        else:
            QMessageBox.warning(self, 
                                    "Warning", 
                                    "Unable to insert the game")
        self.clear()

    def selected_row(self):
        row = self.tb_game.currentRow()
        self.id = self.tb_game.item(row, 0).text()
        self.txt_name.setText(self.tb_game.item(row, 1).text())
        self.txt_developer.setText(self.tb_game.item(row, 2).text())
        self.txt_year.setText(self.tb_game.item(row, 3).text())
        self.txt_price.setText(self.tb_game.item(row, 4).text())
        self.txt_amount.setText(self.tb_game.item(row, 5).text())
        
        self.btn_update.setEnabled(True)
        self.btn_delete.setEnabled(True)
        self.btn_add.setEnabled(False)

        self.txt_name.setEnabled(False)
        self.txt_developer.setEnabled(False)
        self.txt_year.setEnabled(False)

    def update_game(self):
        price = int(self.txt_price.text())
        amount = int(self.txt_amount.text())
        sql = "update game set price = ?, amount = ? where id = ?"
        values = (price, amount, self.id)

        row = cursor.execute(sql, values)
        db.commit()

        if row.rowcount>0:
            QMessageBox.information(self,
                                    "Information",
                                    "Game updated")
            self.show_all_games()
        else:
            QMessageBox.warning(self,
                                "Warning",
                                "Unable to update the game")

    def delete_game(self):
        sql = "delete from game where id = ?"
        values = (self.id, )    # This is how you declare one tuple

        row = cursor.execute(sql, values)
        db.commit()

        if row.rowcount>0:
            QMessageBox.information(self,
                                    "Information",
                                    "Game deleted")
            self.show_all_games()
        else:
            QMessageBox.warning(self,
                                "Warning",
                                "Unable to delete the game")
        self.clear()
            
    def search_game(self):
        name = self.txt_search.text()
        sql = "select * from game where name like ?"
        values = (f"%{name}%", )    # this is how you declare one tuple

        games = cursor.execute(sql, values).fetchall()
        self.show_games(games)

        self.txt_search.setText("")

    def show_all_games(self):
        sql = "select * from game"
        games = cursor.execute(sql).fetchall()

        self.show_games(games)

    def show_games(self, games):
        n = len(games)
        self.tb_game.setRowCount(n)
        row = 0
        for game in games:
            self.tb_game.setItem(row, 0, QTableWidgetItem(str(game[0])))
            self.tb_game.setItem(row, 1, QTableWidgetItem(game[1]))
            self.tb_game.setItem(row, 2, QTableWidgetItem(game[2]))
            self.tb_game.setItem(row, 3, QTableWidgetItem(str(game[3])))
            self.tb_game.setItem(row, 4, QTableWidgetItem(str(game[4])))
            self.tb_game.setItem(row, 5, QTableWidgetItem(str(game[5])))

            row += 1

    def clear(self):
        self.txt_name.setText("")
        self.txt_developer.setText("")
        self.txt_year.setText("")
        self.txt_price.setText("")
        self.txt_amount.setText("")

        self.tb_game.clearSelection()

        self.btn_update.setEnabled(False)
        self.btn_delete.setEnabled(False)
        self.btn_add.setEnabled(True)

        self.txt_name.setEnabled(True)
        self.txt_developer.setEnabled(True)
        self.txt_year.setEnabled(True)

        self.show_all_games()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()