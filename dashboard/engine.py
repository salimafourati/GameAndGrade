import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from scipy.cluster.hierarchy import linkage
features=['gaming_hours', 'study_hours', 'sleep_hours', 'attendance', 'social_activity', 'addiction_score']
def experiment(d,algo,k,C,gamma,kernel,seed):
    d=d.sample(min(240,len(d)),random_state=seed)
    X=StandardScaler().fit_transform(d[features]); P=PCA(n_components=3).fit_transform(X); y=np.digitize(d.grades,[50,75]); out={'points':P.tolist(),'labels':y.tolist(),'algo':algo,'frames':[]}
    if algo=='KNN':
        m=KNeighborsClassifier(n_neighbors=k).fit(X[1:],y[1:]); dist,idx=m.kneighbors(X[:1]); out.update(neighbors=(idx[0]+1).tolist(),distances=dist[0].tolist(),prediction=int(m.predict(X[:1])[0]))
    elif algo=='SVM':
        m=SVC(C=C,gamma=gamma,kernel=kernel).fit(P,y); out['support']=m.support_.tolist(); out['labels']=m.predict(P).tolist(); lo=P.min(0); hi=P.max(0); grid=np.array(np.meshgrid(*[np.linspace(a,b,19) for a,b in zip(lo,hi)])).reshape(3,-1).T; pred=m.predict(grid).reshape(19,19,19); mask=np.zeros(pred.shape,bool)
        for axis in range(3):
            a=[slice(None)]*3;b=a.copy();a[axis]=slice(1,None);b[axis]=slice(None,-1);mask[tuple(a)] |= pred[tuple(a)]!=pred[tuple(b)]
        out['boundary']=grid[mask.ravel()].tolist()
    elif algo=='MLP':
        m=MLPClassifier(hidden_layer_sizes=(10,),max_iter=400,random_state=seed).fit(X,y); a=np.maximum(0,X[:1]@m.coefs_[0]+m.intercepts_[0]); out.update(weights=[w.tolist() for w in m.coefs_],activations=[X[0].tolist(),a[0].tolist(),m.predict_proba(X[:1])[0].tolist()],loss=m.loss_curve_)
    elif algo=='KMeans':
        rng=np.random.default_rng(seed); centers=X[rng.choice(len(X),k,replace=False)]; pca=PCA(n_components=3).fit(X); out['points']=pca.transform(X).tolist()
        for _ in range(30):
            ds=((X[:,None]-centers)**2).sum(2); lab=ds.argmin(1); out['frames'].append({'centers':pca.transform(centers).tolist(),'labels':lab.tolist(),'loss':float(ds.min(1).sum())}); new=np.array([X[lab==i].mean(0) if (lab==i).any() else centers[i] for i in range(k)])
            if np.allclose(new,centers):break
            centers=new
    elif algo=='CAH':
        X=X[:40]; out['points']=P[:40].tolist();out['labels']=[0]*len(X);out['merges']=linkage(X,method='ward').tolist()
    else:
        x=X[:,1]; target=d.grades.to_numpy(); target=(target-target.mean())/target.std(); w=np.array([-1.5,1.5]); out['points']=[];out['labels']=[];out['surface']=[]
        for a in np.linspace(-2,2,31):
            for b in np.linspace(-2,2,31):out['surface'].append([float(a),float(np.mean((a*x+b-target)**2)),float(b)])
        for _ in range(60):
            err=w[0]*x+w[1]-target;out['frames'].append({'position':[float(w[0]),float(np.mean(err**2)),float(w[1])],'loss':float(np.mean(err**2))});w-=.08*2*np.array([np.mean(err*x),err.mean()])
    return out
