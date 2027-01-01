# escultor: campos de distância -> malha lisa, com sombra de cavidade assada. Tudo original.
import numpy as np
class Barro:
    def __init__(s,lo,hi,h):
        s.lo=np.array(lo,np.float32); s.h=h; s.n=(np.ceil((np.array(hi)-s.lo)/h)).astype(int)+1; s.f=np.full(s.n,.08,np.float32)
        s.ax=[s.lo[i]+np.arange(s.n[i],dtype=np.float32)*h for i in range(3)]
    def _cx(s,a,b,m):
        i0=np.clip(((np.minimum(a,b)-m-s.lo)/s.h).astype(int),0,s.n-1); i1=np.clip(((np.maximum(a,b)+m-s.lo)/s.h).astype(int)+2,1,s.n); 
        sl=tuple(slice(i0[i],max(i1[i],i0[i]+1)) for i in range(3)); X=[s.ax[0][sl[0]][:,None,None],s.ax[1][sl[1]][None,:,None],s.ax[2][sl[2]][None,None,:]]; return sl,X
    def _j(s,sl,d,k,op):
        f=s.f[sl]
        if op=="u":
            if k<=0: s.f[sl]=np.minimum(f,d); return
            h=np.clip(.5+.5*(f-d)/k,0,1); s.f[sl]=f+(d-f)*h-k*h*(1-h)
        else:
            k=max(k,1e-4); h=np.clip(.5-.5*(f+d)/k,0,1); s.f[sl]=f+(-d-f)*h+k*h*(1-h)
    def elip(s,c,r,k=.02,op="u",rot=None):
        c=np.array(c,np.float32); r=np.array(r,np.float32)*np.ones(3,np.float32); sl,X=s._cx(c,c,r.max()+k+.03); P=[X[i]-c[i] for i in range(3)]
        if rot is not None:
            P=np.broadcast_arrays(*P); P=[sum(rot[j][i]*P[j] for j in range(3)) for i in range(3)]
        q=np.sqrt(sum((P[i]/r[i])**2 for i in range(3))); g=np.sqrt(sum((P[i]/r[i]**2)**2 for i in range(3)))+1e-9; s._j(sl,(q*(q-1)/g).astype(np.float32),k,op)
    def caps(s,a,b,ra,rb=None,k=.01,op="u",ach=1,rug=None):
        rb=ra if rb is None else rb; a=np.array(a,np.float32); b=np.array(b,np.float32); sl,X=s._cx(a,b,max(ra,rb)+k+.02); ab=b-a; L=float(ab@ab)+1e-12
        t=np.clip(sum((X[i]-a[i])*ab[i] for i in range(3))/L,0,1); D=[X[i]-a[i]-t*ab[i] for i in range(3)]; r=ra+(rb-ra)*t
        if rug: r=r+rug[0]*np.sin(t*rug[1]+rug[2]+np.arctan2(D[0],D[2]+1e-6)*rug[3])
        s._j(sl,(np.sqrt(D[0]**2+(D[1])**2+(D[2]/ach)**2)-r).astype(np.float32),k,op)
    def cadeia(s,P,R,k=.004,op="u"):
        for i in range(len(P)-1): s.caps(P[i],P[i+1],R[i],R[i+1],k,op)
    def corta(s,n,d):  # tira tudo do lado n·p>d
        s.f=np.maximum(s.f,(s.ax[0][:,None,None]*n[0]+s.ax[1][None,:,None]*n[1]+s.ax[2][None,None,:]*n[2]-d).astype(np.float32))
    def pontos(s): return np.meshgrid(*s.ax,indexing="ij",sparse=True)
    def amostra(s,p,f=None):
        f=s.f if f is None else f; q=(p-s.lo)/s.h; q=np.clip(q,0,s.n-1.001); i=q.astype(int); w=q-i; o=0
        for a in(0,1):
            for b in(0,1):
                for c in(0,1): o=o+f[i[:,0]+a,i[:,1]+b,i[:,2]+c]*(w[:,0] if a else 1-w[:,0])*(w[:,1] if b else 1-w[:,1])*(w[:,2] if c else 1-w[:,2])
        return o
    def malha(s):
        f=s.f; g=f<0; S=0; C=np.zeros([n-1 for n in s.n]+[3],np.float32); m=np.zeros([n-1 for n in s.n],np.float32); nx,ny,nz=s.n
        cs=[(a,b,c) for a in(0,1) for b in(0,1) for c in(0,1)]; V=lambda A,c: A[c[0]:nx-1+c[0],c[1]:ny-1+c[1],c[2]:nz-1+c[2]]
        for i,a in enumerate(cs):
            for b in cs[i+1:]:
                if sum(abs(a[q]-b[q]) for q in range(3))!=1: continue
                fa,fb=V(f,a),V(f,b); x=(fa<0)!=(fb<0); t=np.where(x,fa/np.where(x,fa-fb,1),0)
                for q in range(3): C[...,q]+=np.where(x,a[q]+t*(b[q]-a[q]),0)
                m+=x
        at=m>0; idx=np.full(at.shape,-1,np.int32); idx[at]=np.arange(at.sum()); ij=np.argwhere(at); p=s.lo+(ij+C[at]/m[at][:,None])*s.h; F=[]
        for ax in range(3):
            o1,o2=(ax+1)%3,(ax+2)%3; a=[slice(1,-1)]*3; b=[slice(1,-1)]*3; a[ax]=slice(0,-1); b[ax]=slice(1,None); A,B=g[tuple(a)],g[tuple(b)]; e=np.argwhere(A!=B); 
            if not len(e): continue
            dentro=A[tuple(e.T)]; e=e.copy(); e[:,o1]+=1; e[:,o2]+=1; Q=[]
            for u,v in((0,0),(1,0),(1,1),(0,1)):
                z=e.copy(); z[:,o1]-=u; z[:,o2]-=v; Q.append(idx[tuple(z.T)])
            Q=np.stack(Q,1); Q[~dentro]=Q[~dentro][:,::-1]; F.append(Q[:,[0,1,2]]); F.append(Q[:,[0,2,3]])
        F=np.concatenate(F); F=F[(F>=0).all(1)]; e=s.h*.7
        N=np.stack([s.amostra(p+np.eye(3)[q]*e)-s.amostra(p-np.eye(3)[q]*e) for q in range(3)],1); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        ao=np.ones(len(p))
        for d,w in((.008,.35),(.02,.4),(.045,.35)): ao-=w*np.clip(1-s.amostra(p+N*d)/d,0,1)
        # confere orientação
        n0=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]); 
        if (n0*N[F[:,0]]).sum()<0: F=F[:,::-1]
        return p.astype(np.float32),N.astype(np.float32),np.clip(ao,.15,1).astype(np.float32),F.astype(np.uint32)
