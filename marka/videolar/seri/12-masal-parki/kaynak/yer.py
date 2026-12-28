import pyarrow.dataset as ds, pyarrow.fs as fs, pyarrow.compute as pc, sys, json
R='overturemaps-us-west-2/release/2026-12-16.0/'
th,ty,x0,y0,x1,y1,out=sys.argv[1:8]
f=fs.S3FileSystem(anonymous=True,region='us-west-2')
d=ds.dataset(R+f'theme={th}/type={ty}/',filesystem=f,format='parquet')
flt=(pc.field('bbox','xmin')<float(x1))&(pc.field('bbox','xmax')>float(x0))&(pc.field('bbox','ymin')<float(y1))&(pc.field('bbox','ymax')>float(y0))
t=d.to_table(filter=flt);import pyarrow.parquet as pq;pq.write_table(t,out);print(ty,t.num_rows)
