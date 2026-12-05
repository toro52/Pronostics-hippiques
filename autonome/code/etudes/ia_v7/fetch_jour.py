import sys, json, datetime, importlib.util
spec=importlib.util.spec_from_file_location('h','/mnt/project-files/automatisation/historique_pmu.py')
src=open('/mnt/project-files/automatisation/historique_pmu.py').read().split('a, b = [datetime')[0]
ns={}; exec(src,ns)
d=datetime.date.fromisoformat(sys.argv[1]); res=ns['jour'](d)
with open(sys.argv[2],'w') as fo:
  for x in res: fo.write(json.dumps(x,ensure_ascii=False)+"\n")
print(len(res),'courses')
