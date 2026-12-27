# portreleri arka plandan ayır (kâğıt çıkartma görünümü)
import cv2,numpy as np
for n,rect in (('gulsah',None),('dilge',None),('barbaros',None)):
    im=cv2.imread(f'a/{n}.jpg'); s=1000/im.shape[0]; im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    h,w=im.shape[:2]; m=np.full((h,w),cv2.GC_PR_FGD,np.uint8)
    bg=np.median(np.concatenate([im[:60,:60].reshape(-1,3),im[:60,-60:].reshape(-1,3)]),0)
    d=np.abs(im.astype(int)-bg).max(2)
    m[d<14]=cv2.GC_PR_BGD
    m[:8]=cv2.GC_BGD; m[:h//3,:14]=cv2.GC_BGD; m[:h//3,-14:]=cv2.GC_BGD
    m[int(h*.86):,int(w*.3):int(w*.7)]=cv2.GC_FGD
    if n=='barbaros':
        hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m[(hsv[...,1]<34)&(hsv[...,2]>95)]=cv2.GC_BGD
    b=np.zeros((1,65));f=np.zeros((1,65)); cv2.grabCut(im,m,None,b,f,8,cv2.GC_INIT_WITH_MASK)
    a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
    k,l,st,_=cv2.connectedComponentsWithStats(a); a=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
    inv=255-a; k,l,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,k):
        if st[i,4]<2500: a[l==i]=255
    P=40; im2=cv2.copyMakeBorder(im,P,0,P,P,cv2.BORDER_REPLICATE); a=cv2.copyMakeBorder(a,P,0,P,P,cv2.BORDER_CONSTANT)
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9)))
    o=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(37,37))); o=cv2.GaussianBlur(o,(0,0),5); o=np.clip((o.astype(float)-110)*7,0,255)
    ai=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),1.2).astype(float)/255
    out=np.dstack([255*(1-ai[...,None])+im2*ai[...,None],o]).astype(np.uint8)
    cv2.imwrite(f'a/{n}-s.png',out); 
    g=np.full(out.shape[:2]+(3,),(98,111,47),float); al=out[...,3:]/255.; cv2.imwrite(f'look/{n}.jpg',g*(1-al)+out[...,:3]*al)
