import subprocess, textwrap, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle, FancyBboxPatch, Polygon
I='/home/claude/fp/img/'; S='/home/claude/fp/src/'
H='graph [fontname="Carlito", dpi=220, pad=0.1, nodesep=0.3, ranksep=0.4]; node [fontname="Carlito", fontsize=10, shape=box, style=filled, fillcolor="#EAF1FB", color="#2F4B7C"]; edge [fontname="Carlito", fontsize=9, color="#333333"];'
def gv(n,body):
    s='digraph G {\n'+H+'\n'+body+'\n}'
    open(S+n+'.dot','w').write(s)
    subprocess.run(['dot','-Tpng',S+n+'.dot','-o',I+n+'.png'],check=True); subprocess.run(['dot','-Tsvg',S+n+'.dot','-o',I+n+'.svg'],check=True)

gv('utility','''rankdir=LR; U[label="Utility",fillcolor="#2F4B7C",fontcolor=white];
F[label="Functional Correctness"];A[label="Availability"];B[label="Usability"];
F1[label="Ketepatan data"];F2[label="Ketepatan waktu status"];A1[label="Akses katalog & peminjaman"];B1[label="Pencarian mandiri"];
s1[label="QA-02a (H,H): ≥95/100 sampel sesuai",fillcolor="#FFE8CC"];s2[label="QA-02b (H,H): status tampil ≤5 detik",fillcolor="#FFE8CC"];
s3[label="QA-01 (H,M): ketersediaan ≥99% per 7 hari",fillcolor="#FFE8CC"];s4[label="QA-03a (H,L): ≥9/10 berhasil ≤2 menit",fillcolor="#FFE8CC"];s5[label="QA-03b (H,L): respons pencarian <2 detik",fillcolor="#FFE8CC"];
U->{F A B}; F->{F1 F2}; A->A1; B->B1; F1->s1; F2->s2; A1->s3; B1->{s4 s5};''')

gv('it1','''rankdir=LR; W[label="Aplikasi Web"];G[label="API Gateway"];C[label="Catalog\\nService"];R[label="Circulation\\nService"];D[label="Digital Access\\nService"];DB[label="PostgreSQL",shape=cylinder];M[label="Moco PUBA UMI\\n(eksternal)",style="filled,dashed",fillcolor=white];
W->G; G->{C R D}; C->DB; R->DB; D->M;''')
gv('it2','''rankdir=LR; R[label="Circulation\\nService"];DB[label="PostgreSQL\\n(data + outbox)",shape=cylinder];P[label="Outbox Relay"];Q[label="RabbitMQ\\nantrean durable"];U[label="Index Updater\\n(idempoten)"];E[label="Elasticsearch",shape=cylinder];C[label="Catalog\\nService"];
R->DB[label="1 transaksi"];P->DB[label="baca"];P->Q[label="publish"];Q->U[label="consume"];U->E[label="versi baru"];C->E[label="cari"];C->DB[label="fallback",style=dashed];''')
gv('it3','''rankdir=LR; L[label="Load Balancer\\n+ TLS"];A[label="Node aplikasi 1\\nGateway, Catalog,\\nCirculation"];B[label="Node aplikasi 2\\nGateway, Catalog,\\nCirculation"];D[label="Node data\\nPostgreSQL, RabbitMQ,\\nElasticsearch"];K[label="Backup harian",shape=cylinder];O[label="Monitoring\\nhealth check 5 dtk",fillcolor="#FFF2CC"];
L->{A B}; A->D; B->D; D->K; O->{A B D}[style=dashed];''')

gv('context','''rankdir=LR; node[shape=box];
m[label="Mahasiswa / Dosen"];p[label="Staf PUBA"];f[label="Staf FIKOM"];a[label="Pengelola / Admin TI"];
s[label="«sistem»\\nLayanan Perpustakaan\\nStudent Learning Platform",fillcolor="#2F4B7C",fontcolor=white,height=1.2,width=2.4];
x[label="«eksternal»\\nMoco PUBA UMI",style="filled,dashed",fillcolor=white];y[label="«eksternal»\\nMyLibrary",style="filled,dashed",fillcolor=white];z[label="«eksternal»\\nAkun kampus (asumsi)",style="filled,dashed",fillcolor=white];
m->s[label="cari, perpanjang"];p->s[label="pinjam, kembali"];f->s[label="data koleksi"];a->s[label="kebijakan, pantau"];
s->x[label="akses digital"];s->y[label="data anggota/pinjaman"];s->z[label="autentikasi"];''')

gv('blueprint','''rankdir=TB; compound=true; ranksep=0.35;
subgraph cluster_p{label="Lapisan presentasi";style=rounded;fontname=Carlito; W[label="Web Katalog (responsif)"];Pn[label="Panel Sirkulasi"];}
subgraph cluster_g{label="Lapisan akses";style=rounded;fontname=Carlito; G[label="API Gateway: routing, autentikasi, peran, health check",width=5];}
subgraph cluster_s{label="Lapisan layanan";style=rounded;fontname=Carlito; C[label="Catalog Service"];R[label="Circulation Service"];D[label="Digital Access Service"];U[label="Index Updater"];}
subgraph cluster_d{label="Lapisan data & pesan";style=rounded;fontname=Carlito; E[label="Elasticsearch",shape=cylinder];DB[label="PostgreSQL",shape=cylinder];Q[label="RabbitMQ"];}
X[label="Moco PUBA UMI / MyLibrary",style="filled,dashed",fillcolor=white];
{W Pn}->G; G->{C R D}; C->E; R->DB; R->Q[label="event (via outbox)"]; Q->U; U->E; C->DB[style=dashed,label="fallback"]; D->X;''')

gv('style','''rankdir=TB; UI[label="Antarmuka pengguna (satu)"];G[label="API Gateway"];
a[label="Layanan Katalog\\n(domain: pencarian)"];b[label="Layanan Sirkulasi\\n(domain: transaksi)"];c[label="Layanan Akses Digital\\n(domain: integrasi)"];db[label="Basis data bersama, skema dipisah per domain",shape=cylinder,width=4];
UI->G;G->{a b c};{a b c}->db;''')
gv('pattern','''rankdir=LR; P[label="Publisher\\nCirculation Service\\n+ Outbox"];B[label="Broker\\nRabbitMQ\\nStatusBukuBerubah"];S[label="Subscriber\\nIndex Updater"];V[label="Read model\\nElasticsearch",shape=cylinder];Qy[label="Query\\nCatalog Service"];W[label="Write model\\nPostgreSQL",shape=cylinder];
P->W[label="tulis"];P->B[label="publish"];S->B[label="subscribe"];S->V[label="proyeksi"];Qy->V[label="baca"];''')

def cls(n,name,attrs=(),ops=(),st=''):
    r=lambda L:''.join(f'<TR><TD ALIGN="LEFT" BORDER="0">{x}</TD></TR>' for x in L) or '<TR><TD BORDER="0"> </TD></TR>'
    head=(f'&laquo;{st}&raquo;<BR/>' if st else '')+f'<B>{name}</B>'
    return f'{n}[shape=plain,style="",label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" BGCOLOR="#EAF1FB"><TR><TD>{head}</TD></TR><HR/>{r(attrs)}<HR/>{r(ops)}</TABLE>>];\n'
gen='arrowhead=empty,style=dashed'; dep='arrowhead=vee,style=dashed'
gv('class','rankdir=TB; nodesep=0.25; ranksep=0.55;\n'+
 cls('A','Anggota',['- id: UUID','- nomorInduk: String','- peran: Peran'],['+ bolehPinjam(): boolean'])+
 cls('P','Peminjaman',['- id: UUID','- tglPinjam: Date','- jatuhTempo: Date','- tglKembali: Date [0..1]','- jumlahPerpanjangan: int'],['+ perpanjang(): void','+ kembalikan(tgl): void','+ hitungDenda(): Money'])+
 cls('E','Eksemplar',['- barcode: String','- status: StatusEksemplar','- versi: long'],['+ pinjam(): void','+ kembalikan(): void'])+
 cls('B','Buku',['- isbn: String','- judul: String','- pengarang: String'],['+ jumlahTersedia(): int'])+
 cls('K','LokasiRak',['- unit: Unit','- kodeRak: String'])+
 cls('O','OutboxEvent',['- eventId: UUID','- eksemplarId: UUID','- versi: long','- terkirim: boolean'],['+ tandaiTerkirim(): void'])+
 'edge[arrowhead=none]; A->P[taillabel="1",headlabel="0..*",label=" meminjam"]; E->P[taillabel="1",headlabel="0..*"]; B->E[taillabel="1",headlabel="1..*",arrowtail=diamond,dir=back]; E->K[taillabel="0..*",headlabel="1"]; E->O[label=" memicu",arrowhead=vee,style=dashed]; {rank=same;A;B}')

gv('strategy','rankdir=BT;\n'+cls('I','AturanPinjam',[],['+ validasi(a, e): Hasil','+ jatuhTempo(tgl): Date'],'interface')+
 cls('P','AturanPuba',['- maksBuku = 5','- lamaHari = 7','- maksPerpanjang = 1','- dendaPerHari = 1000'],['+ validasi(a, e): Hasil','+ jatuhTempo(tgl): Date'])+
 cls('F','AturanFikom',['- bacaDiTempat = true'],['+ validasi(a, e): Hasil','+ jatuhTempo(tgl): Date'])+
 cls('C','LayananPeminjaman',['- aturan: AturanPinjam'],['+ pinjam(a, e): Peminjaman'])+
 f'P->I[{gen}];F->I[{gen}];C->I[arrowhead=vee,constraint=false];{{rank=same;C;I}}')
gv('adapter','rankdir=BT;\n'+cls('T','KoleksiDigitalPort',[],['+ cari(q): List&lt;Koleksi&gt;','+ tautanAkses(id, anggota): URL'],'interface')+
 cls('A','MocoAdapter',['- klien: MocoClient'],['+ cari(q): List&lt;Koleksi&gt;','+ tautanAkses(id, anggota): URL'])+
 cls('M','MocoClient',[],['+ (operasi eksternal,','   kontrak belum dikonfirmasi)'],'adaptee')+
 cls('C','LayananAksesDigital',['- port: KoleksiDigitalPort'],['+ buka(id): URL'])+
 f'A->T[{gen}];M->A[dir=back,arrowtail=vee];C->T[arrowhead=vee,constraint=false];{{rank=same;A;M}}{{rank=same;C;T}}')
gv('facade','rankdir=TB;\n'+cls('G','SirkulasiController',[],['+ postPeminjaman()','+ postPengembalian()'])+
 cls('F','SirkulasiFacade',[],['+ pinjam(anggotaId, barcode)','+ kembalikan(barcode)','+ perpanjang(pinjamId)'])+
 cls('A','AnggotaRepository',[],['+ kunci(id): Anggota'])+cls('E','EksemplarRepository',[],['+ kunci(barcode)'])+cls('R','AturanPinjam',[],['+ validasi()'],'interface')+cls('P','PeminjamanRepository',[],['+ simpan(p)'])+cls('O','OutboxRepository',[],['+ tambah(ev)'])+
 f'G->F[{dep}];F->{{A E R P O}}[{dep}];')

gv('component','rankdir=LR; nodesep=0.25; node[shape=component];\n'
 'W[label="«component»\\nWeb App"];G[label="«component»\\nAPI Gateway"];C[label="«component»\\nCatalog Service"];R[label="«component»\\nCirculation Service"];D[label="«component»\\nDigital Access"];P[label="«component»\\nOutbox Relay"];U[label="«component»\\nIndex Updater"];\n'
 'node[shape=circle,width=0.18,height=0.18,fixedsize=true,label="",fillcolor=white]; ia[xlabel="IAPI"];ic[xlabel="ISearch"];ir[xlabel="ICirculation"];id[xlabel="IDigital"];ie[xlabel="IEvent"];\n'
 'G->ia[dir=none];W->ia[style=dashed,arrowhead=vee]; C->ic[dir=none];G->ic[style=dashed]; R->ir[dir=none];G->ir[style=dashed]; D->id[dir=none];G->id[style=dashed]; U->ie[dir=none];P->ie[style=dashed]; R->P[style=dashed,label="outbox"];')
gv('package','rankdir=LR; node[shape=folder];\n'
 'a[label="presentation\\n(web, controller)"];b[label="application\\n(SirkulasiFacade, use case)"];c[label="domain\\n(entitas, AturanPinjam, port)"];d[label="infrastructure\\n(repository, MocoAdapter,\\nbroker, search)"];\n'
 'edge[style=dashed,arrowhead=vee]; a->b; b->c; d->c[label="implements"];')
gv('state','rankdir=LR; node[shape=box,style="rounded,filled"];\n'
 'i[shape=circle,label="",width=0.2,fillcolor=black];f[shape=doublecircle,label="",width=0.14,fillcolor=black];T[label="Tersedia"];D[label="Dipinjam"];L[label="Terlambat"];R[label="Perbaikan"];X[label="TidakAktif"];\n'
 'i->T; T->D[label="pinjam [lolos aturan] / catat event"];D->T[label="kembalikan"];D->D[label="perpanjang [ke-0, belum lewat tempo]"];D->L[label="lewatJatuhTempo"];L->T[label="kembalikan / hitung denda"];T->R[label="laporRusak"];R->T[label="selesaiPerbaikan"];R->X[label="hapusKoleksi"];X->f;')

gv('deployment','rankdir=TB; compound=true; fontname=Carlito;\n'
 'subgraph cluster_c{label="«device» Perangkat pengguna";fontname=Carlito; b[label="«executionEnvironment»\\nPeramban\\n«artifact» web-app"];}\n'
 'subgraph cluster_k{label="«node» Cloud VPC";fontname=Carlito; lb[label="«node» Load Balancer (TLS)"];\n'
 'a1[shape=box3d,label="«device» VM App-1\\n«executionEnvironment» Docker\\ngateway, catalog, circulation,\\ndigital, relay, updater"];a2[shape=box3d,label="«device» VM App-2\\n«executionEnvironment» Docker\\ngateway, catalog, circulation,\\ndigital, relay, updater"];\n'
 'd[shape=box3d,label="«device» VM Data\\nPostgreSQL, RabbitMQ,\\nElasticsearch"];s[label="«node» Object storage\\n«artifact» backup"];}\n'
 'x[shape=box3d,label="«node» Moco / MyLibrary"];\n'
 'edge[dir=none]; b->lb[label="HTTPS"];lb->a1[label="HTTP"];lb->a2[label="HTTP"];a1->d[label="TCP/TLS, AMQPS"];a2->d[label="TCP/TLS, AMQPS"];d->s[label="HTTPS"];a2->x[label="HTTPS"];')

# ---- matplotlib diagrams ----
plt.rcParams['font.family']='Carlito'
def canvas(w,h):
    f=plt.figure(figsize=(w/10,h/10));a=f.add_axes([0,0,1,1]);a.set_xlim(0,w);a.set_ylim(h,0);a.axis('off');return f,a
def save(f,n): f.savefig(I+n+'.png',dpi=220); f.savefig(I+n+'.svg'); plt.close(f)
def line(a,p,q,dash=False,head=False,lab=None,fs=8):
    a.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle='->' if head else '-',ls='--' if dash else '-',lw=.8,shrinkA=0,shrinkB=0))
    if lab:a.text((p[0]+q[0])/2,(p[1]+q[1])/2-.4,lab,fontsize=fs,ha='center',va='bottom',bbox=dict(fc='white',ec='none',pad=.4))
def actor(a,x,y,n):
    a.add_patch(Circle((x,y),1,fill=False));
    for s in [((x,y+1),(x,y+4)),((x-1.7,y+2),(x+1.7,y+2)),((x,y+4),(x-1.5,y+6)),((x,y+4),(x+1.5,y+6))]: line(a,*s)
    a.text(x,y+6.5,n,ha='center',va='top',fontsize=8)
f,a=canvas(74,52)
a.add_patch(Rectangle((14,1),42,49,fill=False));a.text(35,3,'Layanan Perpustakaan UMI',ha='center',fontsize=9,weight='bold')
def uc(x,y,t,w=17):
    a.add_patch(Ellipse((x,y),w,5.6,fc='#EAF1FB',ec='#2F4B7C'));a.text(x,y,t,ha='center',va='center',fontsize=8)
B={'c':(24,9,'UC-01 Cari koleksi'),'r':(24,17,'UC-04 Perpanjang'),'d':(24,25,'UC-05 Akses digital'),'p':(24,33,'UC-02 Pinjam buku'),'k':(24,41,'UC-03 Kembalikan')}
I_={'au':(47,21,'Autentikasi'),'v':(47,33,'Validasi aturan'),'dn':(47,46,'Hitung denda')}
for v in B.values(): uc(*v)
for v in I_.values(): uc(*v,w=14)
actor(a,6,9,'Mahasiswa /\nDosen');actor(a,6,33,'Staf PUBA');actor(a,67,6,'Staf FIKOM');actor(a,67,21,'Akun kampus\n«system»');actor(a,67,36,'Moco PUBA\n«system»')
for t in ['c','r','d']: line(a,(8,12),(15.5,B[t][1]))
for t in ['p','k','c']: line(a,(8,35),(15.5,B[t][1]))
line(a,(65,8),(32.5,9.5));line(a,(65,23),(54,21.5));line(a,(65,38),(32.5,25.5))
for s,t,l in [('r','au','«include»'),('d','au','«include»'),('p','v','«include»')]:
    line(a,(B[s][0]+8.3,B[s][1]),(I_[t][0]-7,I_[t][1]),True,True)
    a.text((B[s][0]+8.3+I_[t][0]-7)/2,(B[s][1]+I_[t][1])/2-.6,l,fontsize=6.5,ha='center',bbox=dict(fc='white',ec='none',pad=.3))
line(a,(I_['dn'][0]-7,I_['dn'][1]-.5),(B['k'][0]+7,B['k'][1]+1.5),True,True)
a.text(34,46.5,'«extend»\n[terlambat]',fontsize=6.5,ha='center',bbox=dict(fc='white',ec='none',pad=.3))
save(f,'usecase')

def seq(n,names,msgs,frames,h):
    f,a=canvas(68,h);xs=[5+i*(58/(len(names)-1)) for i in range(len(names))]
    for x,t in zip(xs,names):
        a.add_patch(Rectangle((x-4.6,.5),9.2,4.5,fc='#EAF1FB',ec='#2F4B7C'));a.text(x,2.75,t,ha='center',va='center',fontsize=8);line(a,(x,5),(x,h-1),True)
    for y,s,t,l,ret in msgs:
        if s==t:
            a.plot([xs[s],xs[s]+3,xs[s]+3],[y-1,y-1,y+.6],'k',lw=.8);line(a,(xs[s]+3,y+.6),(xs[s],y+.6),head=True);a.text(xs[s]+3.5,y,l,fontsize=7.5,va='center')
        else: line(a,(xs[s],y),(xs[t],y),ret,True,l,7.5)
    for y1,y2,t,split,g2 in frames:
        a.add_patch(Rectangle((1,y1),66,y2-y1,fill=False,lw=.8));a.text(1.4,y1+1.4,t,fontsize=7.5,weight='bold')
        if split:a.plot([1,67],[split,split],'k--',lw=.8);a.text(1.4,split+1.6,g2,fontsize=7.5,weight='bold')
    save(f,n)
seq('sequence',['Staf PUBA','Panel /\nGateway','Circulation\nService','PostgreSQL','Outbox\nRelay','RabbitMQ','Index\nUpdater','Elastic-\nsearch'],
 [(8,0,1,'pinjam(anggota, barcode)',0),(11,1,2,'POST /peminjaman',0),(14,2,3,'BEGIN; kunci baris',0),(17,3,2,'data anggota, eksemplar',1),(20,2,2,'validasi aturan',0),
  (26,2,3,'simpan pinjam + outbox; COMMIT',0),(29,2,1,'201 berhasil',1),(32,4,3,'baca event belum terkirim',0),(35,4,5,'publish (confirm)',0),(38,5,6,'StatusBukuBerubah',0),(41,6,7,'update jika versi lebih baru',0),(44,6,5,'ack',1),
  (50,2,3,'ROLLBACK',0),(53,2,1,'409 + alasan penolakan',1)],[(22,56,'alt [aturan lolos]',47,'[else]')],58)

f,a=canvas(68,62)
for i,t in enumerate(['Staf PUBA','Circulation Service','Index Updater']):
    a.add_patch(Rectangle((1+i*22,1),22,60,fill=False));a.text(12+i*22,3.2,t,ha='center',weight='bold',fontsize=9)
def act(x,y,t):
    a.add_patch(FancyBboxPatch((x-9,y-2.2),18,4.4,boxstyle='round,pad=0,rounding_size=1.5',fc='#EAF1FB',ec='#2F4B7C'));a.text(x,y,t,ha='center',va='center',fontsize=8)
def dia(x,y): a.add_patch(Polygon([(x,y-2),(x+2.6,y),(x,y+2),(x-2.6,y)],fc='white',ec='k'))
def path(*p,lab=None,lp=None):
    for i in range(len(p)-1): line(a,p[i],p[i+1],head=(i==len(p)-2))
    if lab:a.text(*lp,lab,fontsize=7.5)
a.add_patch(Circle((12,7),.9,color='k'));act(12,12,'Pindai barcode buku');path((12,8),(12,9.8));act(34,12,'Cari pinjaman aktif');path((21,12),(25,12));dia(34,20);path((34,14.2),(34,18))
act(12,20,'Tampilkan penolakan');path((31.4,20),(21,20),lab='[tidak ada]',lp=(23,19.3))
act(34,28,'Catat tanggal kembali');path((34,22),(34,25.8),lab='[ada]',lp=(35,24));dia(34,35);path((34,30.2),(34,33))
act(34,42,'Hitung denda');path((34,37),(34,39.8),lab='[terlambat]',lp=(35,39))
act(34,50,'Status Tersedia +\nsimpan outbox (commit)');path((34,44.2),(34,47.8));path((36.6,35),(44,35),(44,50),(43,50),lab='[tepat waktu]',lp=(37,34.3))
act(56,50,'Perbarui indeks');path((43,51.5),(47,51.5))
def end(x,y):a.add_patch(Circle((x,y),1.2,fill=False));a.add_patch(Circle((x,y),.7,color='k'))
end(56,57);path((56,52.2),(56,55.8));end(12,27);path((12,22.2),(12,25.8))
save(f,'activity')

# ================= REVISI SESUAI UTS (U5, U7) =================
gv('context','''rankdir=LR;
m[label="Mahasiswa / Dosen"];p[label="Staf PUBA"];f[label="Staf FIKOM"];a[label="Pengelola / Tim TI"];
s[label="«sistem»\\nLayanan Perpustakaan UMI\\n(Student Learning Platform)",fillcolor="#2F4B7C",fontcolor=white,height=1.2,width=2.4];
x[label="«eksternal»\\nSIAKAD",style="filled,dashed",fillcolor=white];y[label="«eksternal»\\nPenyedia Koleksi Digital",style="filled,dashed",fillcolor=white];
m->s[label="cari, perpanjang,\\nakses digital, pengingat"];p->s[label="pinjam, kembali"];f->s[label="data koleksi fakultas"];a->s[label="kebijakan, pantau"];
s->x[label="verifikasi akun"];s->y[label="akses konten digital"];''')

gv('blueprint','''rankdir=TB; compound=true; nodesep=0.2; ranksep=0.3;
subgraph cluster_p{label="Presentation layer";style=rounded;fontname=Carlito;K[label="Katalog Web"];S[label="Panel Sirkulasi"];Pb[label="Pembaca Koleksi\\nDigital"];}
G[label="API Gateway (health check tiap 5 detik)",fillcolor="#D6E4F7",width=6.5];
subgraph cluster_b{label="Business logic layer";style=rounded;fontname=Carlito;C[label="Catalog Service\\n(2 instans)"];N[label="Notification\\nService"];R[label="Circulation Service\\n(2 instans)"];A[label="Auth\\nService"];D[label="Digital Collection\\nService"];Q[label="RabbitMQ",fillcolor="#FFF2CC"];U[label="Index Updater"];}
subgraph cluster_d{label="Data layer";style=rounded;fontname=Carlito;E[label="Elasticsearch",shape=cylinder];DB[label="PostgreSQL\\n(primer + replika)",shape=cylinder];O[label="Object Storage\\n+ CDN",shape=cylinder];}
subgraph cluster_x{label="Sistem eksternal";style=rounded;fontname=Carlito;SI[label="SIAKAD",fillcolor="#F2F2F2"];PD[label="Penyedia Koleksi\\nDigital",fillcolor="#F2F2F2"];}
{K S Pb}->G; G->{C R A D}; R->Q[label="publish"]; Q->N[label="subscribe"]; Q->U[label="subscribe"]; U->E; C->E; R->DB; D->O; A->SI; D->PD;''')

gv('it1','''rankdir=LR; W[label="Katalog Web,\\nPanel Sirkulasi,\\nPembaca Digital"];G[label="API Gateway"];C[label="Catalog\\nService"];R[label="Circulation\\nService"];D[label="Digital Collection\\nService"];AU[label="Auth\\nService"];DB[label="PostgreSQL",shape=cylinder];ES[label="Elasticsearch",shape=cylinder];SI[label="SIAKAD",style="filled,dashed",fillcolor=white];PD[label="Penyedia Koleksi\\nDigital",style="filled,dashed",fillcolor=white];
W->G; G->{C R D AU}; C->ES; R->DB; AU->SI; D->PD;''')
gv('it2','''rankdir=LR; R[label="Circulation\\nService"];DB[label="PostgreSQL\\n(data + outbox)",shape=cylinder];P[label="Outbox Relay"];Q[label="RabbitMQ\\nantrean durable"];U[label="Index Updater\\n(idempoten)"];N[label="Notification\\nService"];E[label="Elasticsearch",shape=cylinder];C[label="Catalog\\nService"];
R->DB[label="1 transaksi"];P->DB[label="baca"];P->Q[label="publish"];Q->U[label="subscribe"];Q->N[label="subscribe"];U->E[label="versi baru"];C->E[label="cari"];C->DB[label="fallback (replika)",style=dashed];''')
gv('it3','''rankdir=LR; G[label="API Gateway\\nhealth check 5 dtk\\n+ pengalihan"];C1[label="Catalog #1"];C2[label="Catalog #2"];R1[label="Circulation #1"];R2[label="Circulation #2"];P[label="PostgreSQL\\nprimer",shape=cylinder];RP[label="PostgreSQL\\nreplika",shape=cylinder];O[label="Monitoring\\n& alarm",fillcolor="#FFF2CC"];
G->{C1 C2 R1 R2}; R1->P; R2->P; P->RP[label="replikasi"]; O->{G P}[style=dashed];''')
gv('pattern','''rankdir=LR; P[label="Publisher\\nCirculation Service\\n+ Outbox"];B[label="Broker\\nRabbitMQ\\nStatusBukuBerubah"];S[label="Subscriber\\nIndex Updater"];N[label="Subscriber\\nNotification Service"];V[label="Read model\\nElasticsearch",shape=cylinder];Qy[label="Query\\nCatalog Service"];W[label="Write model\\nPostgreSQL",shape=cylinder];
P->W[label="tulis"];P->B[label="publish"];S->B[label="subscribe"];N->B[label="subscribe"];S->V[label="proyeksi"];Qy->V[label="baca"];''')
gv('layered','''rankdir=TB; nodesep=0.3; ranksep=0.35; node[width=5.2];
a[label="Presentation layer: Katalog Web, Panel Sirkulasi, Pembaca Koleksi Digital"];
g[label="API Gateway: routing, health check, kontrol akses"];
b[label="Business logic layer: Catalog, Circulation, Auth, Notification, Digital Collection, Index Updater"];
d[label="Data layer: Elasticsearch, PostgreSQL, Object Storage + CDN",shape=cylinder];
x[label="Sistem eksternal: SIAKAD, Penyedia Koleksi Digital",style="filled,dashed",fillcolor=white];
a->g->b->d; b->x[constraint=false]; d->x[style=invis];''')
gv('deployment','''rankdir=TB; compound=true; fontname=Carlito;
subgraph cluster_c{label="«device» Perangkat pengguna";fontname=Carlito; b[label="«executionEnvironment» Peramban\\n«artifact» katalog-web, panel, pembaca"];}
subgraph cluster_k{label="«node» Cloud VPC";fontname=Carlito;
g[shape=box3d,label="«device» VM Gateway\\n«executionEnvironment» Docker\\ngateway, auth, notification,\\ndigital-collection"];
a1[shape=box3d,label="«device» VM App-1\\n«executionEnvironment» Docker\\ncatalog #1, circulation #1,\\nrelay, index-updater"];a2[shape=box3d,label="«device» VM App-2\\n«executionEnvironment» Docker\\ncatalog #2, circulation #2"];
d[shape=box3d,label="«device» VM Data-Primer\\nPostgreSQL primer,\\nRabbitMQ, Elasticsearch"];dr[shape=box3d,label="«device» VM Data-Replika\\nPostgreSQL replika"];s[shape=cylinder,label="«node» Object Storage + CDN\\n«artifact» berkas digital, backup"];}
x[shape=box3d,label="«node» SIAKAD",style="filled,dashed",fillcolor=white];y[shape=box3d,label="«node» Penyedia Koleksi Digital",style="filled,dashed",fillcolor=white];
edge[dir=none]; b->g[label="HTTPS"];g->a1[label="HTTP"];g->a2[label="HTTP"];a1->d[label="TCP/TLS, AMQPS"];a2->d[label="TCP/TLS"];d->dr[label="replikasi"];g->s[label="HTTPS"];g->x[label="HTTPS"];g->y[label="HTTPS"];''')
gv('component','''rankdir=LR; nodesep=0.22; node[shape=component];
W[label="«component»\\nKatalog Web / Panel /\\nPembaca"];G[label="«component»\\nAPI Gateway"];C[label="«component»\\nCatalog Service"];R[label="«component»\\nCirculation Service"];D[label="«component»\\nDigital Collection"];AU[label="«component»\\nAuth Service"];N[label="«component»\\nNotification Service"];P[label="«component»\\nOutbox Relay"];U[label="«component»\\nIndex Updater"];
node[shape=circle,width=0.18,height=0.18,fixedsize=true,label="",fillcolor=white]; ia[xlabel="IAPI"];ic[xlabel="ISearch"];ir[xlabel="ICirculation"];id[xlabel="IDigital"];iu[xlabel="IAuth"];ie[xlabel="IEvent"];
G->ia[dir=none];W->ia[style=dashed,arrowhead=vee]; C->ic[dir=none];G->ic[style=dashed]; R->ir[dir=none];G->ir[style=dashed]; D->id[dir=none];G->id[style=dashed]; AU->iu[dir=none];G->iu[style=dashed]; P->ie[dir=none];U->ie[style=dashed];N->ie[style=dashed]; R->P[style=dashed,label="outbox"];''')
gv('adapter','rankdir=BT;\n'+cls('T','KoleksiDigitalPort',[],['+ cari(q): List&lt;Koleksi&gt;','+ tautanAkses(id, anggota): URL'],'interface')+
 cls('A','PenyediaDigitalAdapter',['- klien: KlienPenyedia'],['+ cari(q): List&lt;Koleksi&gt;','+ tautanAkses(id, anggota): URL'])+
 cls('M','KlienPenyedia',[],['+ (operasi eksternal,','   kontrak belum dikonfirmasi)'],'adaptee')+
 cls('C','DigitalCollectionService',['- port: KoleksiDigitalPort'],['+ buka(id): URL'])+
 f'A->T[{gen}];M->A[dir=back,arrowtail=vee];C->T[arrowhead=vee,constraint=false];{{rank=same;A;M}}{{rank=same;C;T}}')

# use case
f,a=canvas(74,56)
a.add_patch(Rectangle((14,1),42,54,fill=False));a.text(35,3,'Layanan Perpustakaan UMI',ha='center',fontsize=9,weight='bold')
B={'c':(24,9,'UC-01 Cari koleksi'),'r':(24,17,'UC-04 Perpanjang'),'d':(24,25,'UC-05 Akses digital'),'p':(24,33,'UC-02 Pinjam buku'),'k':(24,41,'UC-03 Kembalikan'),'n':(24,49,'UC-06 Pengingat tenggat')}
I_={'au':(47,21,'Autentikasi'),'v':(47,33,'Validasi aturan'),'dn':(47,44,'Hitung denda')}
for v in B.values(): uc(*v)
for v in I_.values(): uc(*v,w=14)
actor(a,6,9,'Mahasiswa /\nDosen');actor(a,6,36,'Staf PUBA');actor(a,67,5,'Staf FIKOM');actor(a,67,19,'SIAKAD\n«system»');actor(a,67,34,'Penyedia koleksi\ndigital «system»')
for t in ['c','r','d','n']: line(a,(8,12),(15.5,B[t][1]))
for t in ['p','k','c']: line(a,(8,38),(15.5,B[t][1]))
line(a,(65,7),(32.5,9.5));line(a,(65,22),(54,21.5));line(a,(65,37),(32.5,26))
for s,t in [('r','au'),('d','au'),('p','v')]:
    line(a,(B[s][0]+8.3,B[s][1]),(I_[t][0]-7,I_[t][1]),True,True)
    a.text((B[s][0]+8.3+I_[t][0]-7)/2,(B[s][1]+I_[t][1])/2-.6,'«include»',fontsize=6.5,ha='center',bbox=dict(fc='white',ec='none',pad=.3))
line(a,(I_['dn'][0]-7,I_['dn'][1]-.5),(B['k'][0]+7,B['k'][1]+1.2),True,True)
a.text(36,43.5,'«extend»\n[terlambat]',fontsize=6.5,ha='center',bbox=dict(fc='white',ec='none',pad=.3))
save(f,'usecase')

# activity peminjaman
f,a=canvas(68,62)
for i,t in enumerate(['Staf PUBA','Circulation Service','Index Updater']):
    a.add_patch(Rectangle((1+i*22,1),22,60,fill=False));a.text(12+i*22,3.2,t,ha='center',weight='bold',fontsize=9)
a.add_patch(Circle((12,7),.9,color='k'));act(12,12,'Pindai kartu\n& barcode buku');path((12,8),(12,9.8));act(34,12,'Cari anggota\n& eksemplar');path((21,12),(25,12))
dia(34,21);path((34,14.2),(34,19));a.text(34,21,'?',ha='center',va='center',fontsize=7);a.text(36.5,17,'tersedia?',fontsize=7.5)
act(34,29,'Periksa batas 5 buku\n& masa pinjam');path((34,23),(34,26.8),lab='[tersedia]',lp=(35,24.6))
dia(34,36);path((34,31.2),(34,34));a.text(36.5,33,'aturan lolos?',fontsize=7.5)
act(12,42,'Tampilkan penolakan\n(buku tidak tersedia /\naturan dilanggar)');path((31.4,21),(12,21),(12,39.6),lab='[tidak]',lp=(18,19.6));path((31.4,36),(12,36),lab='[tidak]',lp=(18,34.6))
act(34,45,'Simpan pinjaman\n+ outbox (commit)');path((34,38),(34,42.8),lab='[ya]',lp=(35,40))
act(56,52,'Perbarui indeks\n(status Dipinjam)');path((43,46),(56,46),(56,49.8))
end(56,58);path((56,54.2),(56,56.8));end(12,52);path((12,44.4),(12,50.8))
save(f,'activity')

gv('layered','''rankdir=TB; nodesep=0.3; ranksep=0.3; node[width=4.6];
a[label="Presentation layer\\nKatalog Web, Panel Sirkulasi,\\nPembaca Koleksi Digital"];
g[label="API Gateway\\nrouting, health check, kontrol akses"];
b[label="Business logic layer\\nCatalog, Circulation, Auth, Notification,\\nDigital Collection, Index Updater"];
d[label="Data layer\\nElasticsearch, PostgreSQL,\\nObject Storage + CDN",shape=cylinder];
x[label="Sistem eksternal\\nSIAKAD, Penyedia Koleksi Digital",style="filled,dashed",fillcolor=white];
a->g->b->d; b->x[constraint=false]; d->x[style=invis];''')
gv('deployment','''rankdir=TB; nodesep=0.25; ranksep=0.4; compound=true;
b[label="«device» Perangkat pengguna\\n«executionEnvironment» Peramban",shape=box3d];
g[shape=box3d,label="«device» VM Gateway\\nDocker: gateway, auth,\\nnotification, digital-collection"];
a1[shape=box3d,label="«device» VM App-1\\nDocker: catalog #1,\\ncirculation #1, relay,\\nindex-updater"];a2[shape=box3d,label="«device» VM App-2\\nDocker: catalog #2,\\ncirculation #2"];
d[shape=box3d,label="«device» VM Data-Primer\\nPostgreSQL primer,\\nRabbitMQ, Elasticsearch"];dr[shape=box3d,label="«device» VM Data-Replika\\nPostgreSQL replika"];
s[shape=cylinder,label="«node» Object Storage + CDN\\nberkas digital, backup"];
x[shape=box3d,label="«node» SIAKAD",style="filled,dashed",fillcolor=white];y[shape=box3d,label="«node» Penyedia\\nKoleksi Digital",style="filled,dashed",fillcolor=white];
edge[dir=none]; b->g[label="HTTPS"];g->a1[label="HTTP"];g->a2[label="HTTP"];a1->d[label="TCP/TLS, AMQPS"];a2->d[label="TCP/TLS"];d->dr[label="replikasi"];g->s[label="HTTPS"];g->x[label="HTTPS"];g->y[label="HTTPS"];
{rank=same;a1;a2;s} {rank=same;x;y;d;dr}''')

gv('style','''rankdir=TB; nodesep=0.2; UI[label="Antarmuka pengguna (tiga)"];G[label="API Gateway"];
a[label="Catalog\\nService"];b[label="Circulation\\nService"];c[label="Digital Collection\\nService"];e[label="Auth\\nService"];n[label="Notification\\nService"];
db[label="Basis data & indeks per kebutuhan:\\nPostgreSQL, Elasticsearch, Object Storage",shape=cylinder,width=4.5];
UI->G;G->{a b c e};{a b c}->db; b->n[style=dashed,label="event"];''')
s=open('build.py').read()
s=s.replace("Diagram konseptual.',14.5,10)","Diagram konseptual.',16.5,12.5)")
s=s.replace("'Sumber acuan: [11]. Kotak: unit layanan; silinder: penyimpanan; panah: arah dependensi.',11,7","'Sumber acuan: [11]. Kotak: unit layanan; silinder: penyimpanan; panah: arah dependensi; putus-putus: event.',12,7.5")
open('build.py','w').write(s)
