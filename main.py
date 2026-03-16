import flet as ft

def main(page: ft.Page):
    def add_todo(e):
        if new_task.value != "":
            new_row = ft.Row()
            cb = ft.Checkbox(label=new_task.value)
            tf = ft.TextField(visible=False)
            btn_edit = ft.Button("edit")
            btn_save = ft.Button("save", visible=False)
            btn_delete = ft.Button("delete", visible=False)
            controls_group = [cb, tf, btn_edit, btn_delete, btn_save]
            btn_edit.on_click = lambda e, cg=controls_group: edit_todo(e, cg)
            btn_save.on_click = lambda e, cg=controls_group: save_todo(e, cg)
            btn_delete.on_click = lambda e, cg=controls_group: delete_todo(e, cg, new_row)
            new_row.controls = [cb, btn_edit, tf, btn_delete, btn_save]
            tasks.controls.append(new_row)
            new_task.value = ""
            page.update()
    
    def edit_todo(e, cg):
        cb, tf, btn_edit, btn_delete, btn_save = cg

        cb.visible = False
        tf.visible = True
        btn_edit.visible = False
        btn_delete.visible = True
        btn_save.visible = True

        tf.value = cb.label
        page.update()

    def delete_todo(e, cg, row):
        cb, tf, btn_edit, btn_delete, btn_save = cg
        
        tasks.controls.remove(row)

        cb.visible = True
        tf.visible = False
        btn_edit.visible = True
        btn_delete.visible = False
        btn_save.visible = False

        page.update()

    def save_todo(e, cg):
        cb, tf, btn_edit, btn_delete, btn_save = cg
        
        cb.label = tf.value

        cb.visible = True
        tf.visible = False
        btn_edit.visible = True
        btn_delete.visible = False
        btn_save.visible = False

        page.update()

    new_task = ft.TextField(hint_text="Whats needs to be done?", width=400)
    tasks = ft.Column()

    page.add(ft.Column(
        controls=[
            ft.Row(
                controls=[
                    new_task, 
                    ft.Button("Add", on_click=add_todo)
                    ])
                ],),
                tasks
    )
        


ft.run(main)