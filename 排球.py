# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox
import tkinter.simpledialog as simpledialog

class User:
    def __init__(self, username: str, password: str, role: str):
        self.username = username
        self.password = password
        self.role = role

    def check_permission(self, operate: str) -> bool:
        if self.role == "裁判":
            return True
        elif self.role == "参赛队伍" and operate == "查看数据":
            return True
        elif self.role == "观众" and operate == "浏览比分":
            return True
        return False

class MatchSession:
    def __init__(self, match_name: str):
        self.match_name = match_name
        self.team_red = "红方"
        self.team_blue = "蓝方"
        self.score_red = 0
        self.score_blue = 0
        self.set_red = 0
        self.set_blue = 0
        self.game_rule = "一局/三局两胜"
        self.penalty_list = []

    def add_score(self, team: str):
        if team == "R":
            self.score_red += 1
        elif team == "B":
            self.score_blue += 1

    def sub_score(self, team: str):
        if team == "R" and self.score_red > 0:
            self.score_red -= 1
        elif team == "B" and self.score_blue > 0:
            self.score_blue -= 1

    def reset_current_set(self):
        self.score_red = 0
        self.score_blue = 0

    def judge_set_win(self):
        r, b = self.score_red, self.score_blue
        if (r >= 21 or b >= 21) and abs(r - b) >= 2:
            if r > b:
                self.set_red += 1
                win = self.team_red
            else:
                self.set_blue += 1
                win = self.team_blue
            self.reset_current_set()
            return win
        return None

    def add_penalty(self, p_type: str, desc: str):
        self.penalty_list.append([p_type, desc])

current_user = None
game_data = MatchSession("沙滩排球XX组半决赛")

def open_login():
    win = tk.Tk()
    win.title("赛事系统登录")
    win.geometry("540x390")
    tk.Label(win, text="赛事系统登录", font=("黑体",19)).pack(pady=22)
    frame_role = tk.Frame(win)
    frame_role.pack()
    var_role = tk.StringVar(value="观众")
    tk.Radiobutton(frame_role, text="裁判", variable=var_role, value="裁判", font=("黑体",12)).grid(row=0,column=0,padx=18)
    tk.Radiobutton(frame_role, text="参赛队伍", variable=var_role, value="参赛队伍", font=("黑体",12)).grid(row=0,column=1,padx=18)
    tk.Radiobutton(frame_role, text="观众", variable=var_role, value="观众", font=("黑体",12)).grid(row=0,column=2,padx=18)
    frame_acc = tk.Frame(win)
    frame_acc.pack(pady=22)
    tk.Label(frame_acc,text="账号：",font=("黑体",12)).grid(row=0,column=0)
    entry_user = tk.Entry(frame_acc,width=30)
    entry_user.grid(row=0,column=1,padx=10)
    tk.Label(frame_acc,text="密码：",font=("黑体",12)).grid(row=1,column=0,pady=13)
    entry_pwd = tk.Entry(frame_acc,width=30,show="*")
    entry_pwd.grid(row=1,column=1,padx=10)
    def login_ok():
        global current_user
        role = var_role.get()
        if role == "观众":
            current_user = User("游客","","观众")
            win.destroy()
            open_main()
        else:
            un = entry_user.get().strip()
            pw = entry_pwd.get().strip()
            if un=="" or pw=="":
                messagebox.showwarning("提示","账号密码不能为空")
                return
            current_user = User(un,pw,role)
            win.destroy()
            open_main()
    tk.Button(win,text="登录",command=login_ok,width=13,bg="#5099ff",font=("黑体",11)).pack()
    win.mainloop()

# 主界面【完全复刻手绘表格：上三单元格 + 下方三竖框】
def open_main():
    root = tk.Tk()
    root.title("赛事管理主界面")
    root.geometry("860x460")

    # 顶部横向三等分（和手绘最上面一行3个格子完全一致）
    top_f = tk.Frame(root,bd=1,relief="solid")
    top_f.pack(fill="x")
    t1 = tk.Frame(top_f,bd=1,relief="solid")
    t2 = tk.Frame(top_f,bd=1,relief="solid")
    t3 = tk.Frame(top_f,bd=1,relief="solid")
    t1.pack(side="left",expand=True,fill="both")
    t2.pack(side="left",expand=True,fill="both")
    t3.pack(side="left",expand=True,fill="both")
    var_t1 = tk.StringVar(value=game_data.match_name)
    var_t2 = tk.StringVar(value=f"局数：{game_data.set_red}/{game_data.set_blue}")
    var_t3 = tk.StringVar(value=f"比分：{game_data.score_red}:{game_data.score_blue}")
    tk.Label(t1,textvariable=var_t1,pady=12).pack()
    tk.Label(t2,textvariable=var_t2,pady=12).pack()
    tk.Label(t3,textvariable=var_t3,pady=12).pack()

    # 下方左中右三列竖框（原型下面三栏）
    bot_f = tk.Frame(root,bd=1,relief="solid")
    bot_f.pack(expand=True,fill="both")
    f_left = tk.Frame(bot_f,bd=1,relief="solid")
    f_mid = tk.Frame(bot_f,bd=1,relief="solid")
    f_right = tk.Frame(bot_f,bd=1,relief="solid")
    f_left.pack(side="left",fill="y")
    f_mid.pack(side="left",expand=True,fill="both")
    f_right.pack(side="right",fill="y")

    # 左侧竖排按钮（原样5个）
    menu_list = ["赛事管理","计分控制台","成绩榜单","用户管理","数据报表"]
    def click_menu(name):
        if name == "计分控制台":
            if current_user.check_permission("查看数据"):
                open_score_win()
            else:
                messagebox.showerror("权限","无权限打开计分面板")
    for item in menu_list:
        tk.Button(f_left,text=item,width=13,command=lambda x=item:click_menu(x)).pack(pady=8)

    # 中间文字原样
    mid_txt = """当前赛事总览面板
正在进行比赛卡片
实时比分+局数总览
今日待办操作提醒
历史赛事快速入口"""
    tk.Label(f_mid,text=mid_txt,pady=35).pack()

    # 右侧通知原样
    right_txt = """赛事通知1（暂停申请）
赛事通知2（换人申请）
赛事通知3（判罚记录）"""
    tk.Label(f_right,text=right_txt,pady=35).pack()

    # 实时刷新顶部数据
    def refresh_top():
        var_t2.set(f"局数：{game_data.set_red}/{game_data.set_blue}")
        var_t3.set(f"比分：{game_data.score_red}:{game_data.score_blue}")
        root.after(200,refresh_top)
    refresh_top()
    root.mainloop()

# 计分判罚界面
def open_score_win():
    win = tk.Toplevel()
    win.title("赛事智能判罚系统")
    win.geometry("700x480")
    f_left = tk.Frame(win,bd=2,relief="solid")
    f_right = tk.Frame(win,bd=2,relief="solid")
    f_left.pack(side="left",expand=True,fill="both",padx=12,pady=12)
    f_right.pack(side="right",expand=True,fill="both",padx=12,pady=12)
    tk.Label(f_left,text=f"{game_data.team_red}    VS    {game_data.team_blue}",font=("黑体",15)).pack(pady=13)
    score_var = tk.StringVar(value=f"{game_data.score_red}:{game_data.score_blue}")
    tk.Label(f_left,textvariable=score_var,font=("黑体",24)).pack(pady=12)
    tk.Label(f_left,text=f"局数：{game_data.set_red}/{game_data.set_blue} | {game_data.game_rule}").pack()
    def refresh_sc():
        score_var.set(f"{game_data.score_red}:{game_data.score_blue}")
    def add_r():
        game_data.add_score("R");refresh_sc()
    def add_b():
        game_data.add_score("B");refresh_sc()
    def sub_r():
        game_data.sub_score("R");refresh_sc()
    def sub_b():
        game_data.sub_score("B");refresh_sc()
    def reset():
        game_data.reset_current_set();refresh_sc()
    def judge():
        res = game_data.judge_set_win()
        refresh_sc()
        if res:
            messagebox.showinfo("本局结束",f"获胜：{res}")
        else:
            messagebox.showinfo("提示","未满足获胜比分条件")
    def sync_daping():
        messagebox.showinfo("同步完成","数据已同步大屏与观众端")
    btn_f = tk.Frame(f_left)
    btn_f.pack(pady=18)
    tk.Button(btn_f,text="+1分(红)",command=add_r).grid(row=0,column=0,padx=5)
    tk.Button(btn_f,text="-1分(红)",command=sub_r).grid(row=0,column=1,padx=5)
    tk.Button(btn_f,text="+1分(蓝)",command=add_b).grid(row=1,column=0,padx=5,pady=5)
    tk.Button(btn_f,text="-1分(蓝)",command=sub_b).grid(row=1,column=1,padx=5,pady=5)
    tk.Button(f_left,text="重置本局",command=reset).pack(pady=4)
    tk.Button(f_left,text="判定本局胜负",command=judge).pack(pady=4)
    tk.Label(f_right,text="即时判罚操作",font=("黑体",13)).pack(pady=10)
    def add_pen(pt):
        d = simpledialog.askstring("录入",f"{pt}详情：")
        if d:
            game_data.add_penalty(pt,d)
            messagebox.showinfo("保存","记录已存入")
    tk.Button(f_right,text="犯规记录",command=lambda:add_pen("犯规记录")).pack(pady=6)
    tk.Button(f_right,text="暂停计时",command=lambda:add_pen("暂停计时")).pack(pady=6)
    tk.Button(f_right,text="队员换位",command=lambda:add_pen("队员换位")).pack(pady=6)
    tk.Button(f_right,text="同步大屏",command=sync_daping).pack(pady=30)

if __name__ == "__main__":
    open_login()