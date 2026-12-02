import tkinter as tk
from tkinter import ttk,filedialog,messagebox
from concurrent.futures import ThreadPoolExecutor
from engine import DocumentIndex

class App(tk.Tk):
    def __init__(self):
        super().__init__(); self.title('DocMind AI | Local document intelligence'); self.geometry('1000x700'); self.minsize(700,480)
        self.index=DocumentIndex(); self.pool=ThreadPoolExecutor(max_workers=1); self.busy=False
        self.configure(bg='#101827'); style=ttk.Style(self); style.theme_use('clam'); style.configure('TButton',padding=9); style.configure('TCheckbutton',padding=5)
        tk.Label(self,text='DocMind AI',font=('Arial',25,'bold'),bg='#101827',fg='white').pack(anchor='w',padx=24,pady=(18,0))
        tk.Label(self,text='PRIVATE WORKSPACE  /  CPU-FIRST DOCUMENT INTELLIGENCE',bg='#101827',fg='#9cb5d2').pack(anchor='w',padx=24,pady=(4,16))
        body=ttk.Panedwindow(self,orient='horizontal'); body.pack(fill='both',expand=True,padx=24,pady=(0,12))
        side=ttk.Frame(body,padding=12); main=ttk.Frame(body,padding=12); body.add(side,weight=1); body.add(main,weight=4)
        ttk.Label(side,text='DOCUMENT LIBRARY',font=('Arial',11,'bold')).pack(anchor='w')
        self.files=tk.Listbox(side,width=28); self.files.pack(fill='both',expand=True,pady=10)
        self.add=ttk.Button(side,text='Import documents',command=self.import_files); self.add.pack(fill='x')
        self.clear=ttk.Button(side,text='Clear library',command=self.reset); self.clear.pack(fill='x',pady=5)
        self.generate=tk.BooleanVar(value=False); ttk.Checkbutton(main,text='Generate with local Ollama model',variable=self.generate).pack(anchor='w')
        self.output=tk.Text(main,wrap='word',font=('Arial',12),padx=15,pady=15,bg='#f6f8fc',fg='#18283b'); self.output.pack(fill='both',expand=True,pady=8)
        self.show('Import documents to begin. Evidence mode retrieves relevant passages. Enable local generation for AI-written answers.')
        self.question=ttk.Entry(main); self.question.pack(fill='x',pady=5); self.question.bind('<Return>',lambda e:self.ask())
        bar=ttk.Frame(main); bar.pack(fill='x'); self.askbtn=ttk.Button(bar,text='Ask question',command=self.ask); self.askbtn.pack(side='left'); self.sum=ttk.Button(bar,text='Summarize library',command=self.summary); self.sum.pack(side='left',padx=5); ttk.Button(bar,text='Export result',command=self.export).pack(side='right')
        self.status=tk.StringVar(value='Ready • Files stay on your computer'); tk.Label(self,textvariable=self.status,bg='#101827',fg='#9cb5d2').pack(anchor='w',padx=24,pady=(0,12))
    def show(self,s): self.output.delete('1.0','end'); self.output.insert('1.0',s)
    def run(self,fn,done):
        if self.busy:return
        self.busy=True; self.status.set('Working… first semantic search may download model weights.')
        for b in (self.add,self.clear,self.askbtn,self.sum):b.state(['disabled'])
        future=self.pool.submit(fn)
        def poll():
            if not future.done(): self.after(100,poll); return
            try: done(future.result()); self.status.set('Ready')
            except Exception as e: messagebox.showerror('DocMind AI',str(e)); self.status.set('Operation failed')
            finally:
                self.busy=False
                for b in (self.add,self.clear,self.askbtn,self.sum):b.state(['!disabled'])
        self.after(100,poll)
    def import_files(self):
        paths=filedialog.askopenfilenames(filetypes=[('Documents','*.pdf *.docx *.txt')]);
        if not paths:return
        def work():
            results=[]
            for p in paths:
                try: results.append((p,self.index.add(p),None))
                except Exception as e: results.append((p,0,str(e)))
            return results
        def done(results):
            from pathlib import Path
            for p,n,e in results:
                if n:self.files.insert('end',f'{Path(p).name} ({n})')
            self.show('\n'.join(f'{p}: {e or str(n)+" chunks imported"}' for p,n,e in results))
        self.run(work,done)
    def ask(self):
        q=self.question.get().strip(); gen=self.generate.get()
        if q:self.run(lambda:self.index.answer(q,gen),self.show)
    def summary(self):
        gen=self.generate.get(); self.run(lambda:self.index.summarize(gen),self.show)
    def reset(self):
        if not self.busy:self.index=DocumentIndex(); self.files.delete(0,'end'); self.show('Library cleared.')
    def export(self):
        p=filedialog.asksaveasfilename(defaultextension='.txt',filetypes=[('Text','*.txt')])
        if p:
            from pathlib import Path
            Path(p).write_text(self.output.get('1.0','end-1c'),encoding='utf-8')
if __name__=='__main__':App().mainloop()
