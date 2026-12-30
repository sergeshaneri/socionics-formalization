"""Fields-RU-02. Structural validation only. Python >= 3.10, no dependencies."""
import argparse, csv, json, re
from pathlib import Path
from datetime import date

# First field = unique row id. ? denotes optional or conditionally required.
SPEC = {
'sources':'source_id uri version accessed sha256 origin rights dependency',
'items':'item_id source_id locator raw lemma upos family kind ?gloss ?microfield ?tier ?frequency_source ?log_frequency ?flags',
'senses':'sense_id item_id gloss frame ?roles ?restriction ?external_id decision',
'membership':'link_id sense_id aspect status psychonym basis ?support_locator',
'semes':'seme_id sense_id feature value diagnostic judge round',
'contexts':'context_id source_id item_id doc author duplicate scene topic genre period local_ref start end length selection',
'votes':'vote_id context_id judge panel round state ?reading ?free_ref ?evidence ?certainty ?speaker ?polarity ?modality ?focus_span',
'decisions':'decision_id vote_id target value ?alternative_group',
'pairs':'pair_id left_id right_id unit task direction block ?source_id',
'ratings':'rating_id pair_id judge round state ?score',
'models':'model_id release sha256 tokenizer key_rule oov pooling rights',
'coverage':'coverage_id item_id model_id mode ?resolved_key',
'splits':'split_id design repeat fold unit target role',
'people':'person_id consent_ref group_id session_policy',
'criteria':'criterion_id person_id judge session independent ?type_code ?probability_ref ?reason',
'texts':'text_id person_id session prompt genre doc duplicate local_ref',
'mapping':'mapping_id sense_id source_id external_id relation judge confidence',
'features':'feature_id context_id method name value evidence_ref',
'codebook':'code_id level symbol definition_ref source_id orientation version',
'codes':'cell_id level object code_id sign',
'exclusions':'exclusion_id stage unit target reason rule_version',
'results':'result_id experiment split_version outcome level n_groups estimate ?lower ?upper ?p_raw ?p_adj coverage control decision deviations',
}
FIELDS={k:[i.lstrip('?') for i in v.split()] for k,v in SPEC.items()}
DRAFT=dict.fromkeys(('experiment primary population effect_min equivalence support '
                     'group_policy criteria negative positive model_id transforms '
                     'multiplicity resampling seed version codebook_sha256 lock_date deviations_file').split())
ENUM={
'origin':'confirmed_manual confirmed_mixed flagged_ai unknown external synthetic',
'kind':'word phrase construction', 'decision_sense':'accepted unresolved excluded',
'status':'core periphery shared unspecified','psychonym':'yes no unknown',
'panel':'sense focus','state':'answered none abstain',
'unit_pair':'contexts senses items','direction':'directed undirected',
'unit_split':'items contexts texts','role':'train dev test excluded',
'design':'L K U T','mode':'direct subword missing composed','independent':'yes no unknown',
'level_code':'aspect tim','sign':'-1 1',
'relation':'exact narrower broader uncertain absent',
'task':'usim relatedness antonymy synonymy substitution association colexification',
}
FK={'source_id':'sources','item_id':'items','sense_id':'senses','context_id':'contexts',
    'vote_id':'votes','pair_id':'pairs','model_id':'models','person_id':'people',
    'frequency_source':'sources','code_id':'codebook'}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def init(d):
    d.mkdir(parents=True,exist_ok=True)
    for k,v in FIELDS.items():
        with (d/(k+'.csv')).open('x',encoding='utf-8',newline='') as f:csv.writer(f).writerow(v)
    with (d/'plan.json').open('x',encoding='utf-8') as f:f.write(json.dumps(DRAFT,indent=2)+'\n')
def validate(d,locked=False):
    data={}
    for k,v in FIELDS.items():
        t=data[k]={}
        with (d/(k+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f,strict=True)
            require(reader.fieldnames==v,k+' headers')
            for n,row in enumerate(reader,2):
                at=f'{k}:{n}'
                require(None not in row and None not in row.values(),at+' width')
                key=row[v[0]]
                require(key not in t,at+' duplicate')
                t[key]=row
                for field in SPEC[k].split():
                    name=field.lstrip('?'); val=row[name]
                    if not val:
                        require(field.startswith('?'),at+' missing '+name)
                        continue
                    require(val.strip()==val,at+' whitespace '+name)
                    opt={('codes','level'):'level_code',('codebook','level'):'level_code',('pairs','unit'):'unit_pair',('splits','unit'):'unit_split',('senses','decision'):'decision_sense'}.get((k,name),name)
                    if opt in ENUM:require(val in ENUM[opt].split(),at+' enum '+name)
                    if name=='sha256':require(re.fullmatch('[0-9a-f]{64}',val),at+' sha256')
                    if name=='accessed':date.fromisoformat(val)
                    if name in ('p_raw','p_adj','coverage','certainty','confidence'):require(0<=float(val)<=1,at+' range')
    seen=set()
    for k,t in data.items():
        for key,r in t.items():
            at=k+':'+key
            for field,tar in FK.items():
                if r.get(field):require(r[field] in data[tar],at+' bad FK '+field)
            if k=='codes':
                require(data['codebook'][r['code_id']]['level']==r['level'],at+' wrong level')
                cell=(k,r['level'],r['object'],r['code_id'])
                require(cell not in seen,at+' duplicate cell')
                seen.add(cell)
            if k=='exclusions':require(r['unit'] in data and r['target'] in data[r['unit']],at+' exclusion')
            if k=='contexts':require(0<=int(r['start'])<int(r['end'])<=int(r['length']),at+' span')
            if k=='items':require(bool(r['log_frequency'])==bool(r['frequency_source']),at+' frequency')
            if k=='pairs':
                require(r['left_id']!=r['right_id'] and all(r[a] in data[r['unit']] for a in ('left_id','right_id')),at+' pair')
            if k=='decisions':
                v=data['votes'][r['vote_id']]
                require(v['state']=='answered',at+' invalid vote')
                if v['panel']=='sense':require(r['target'] in data['senses'] and data['senses'][r['target']]['item_id']==data['contexts'][v['context_id']]['item_id'] and r['value'] in '1 2 3 4 5'.split(),at+' sense')
                else:require(r['value'] in ('0','1'),at+' binary')
            if k=='ratings':
                require((r['state']=='answered')==bool(r['score']),at+' score')
                if r['score'] and data['pairs'][r['pair_id']]['task']=='usim':require(int(r['score']) in range(1,6),at+' Usim')
            if k in ('membership','coverage','decisions','votes','ratings'):
                cols={'membership':'sense_id aspect','decisions':'vote_id target','coverage':'item_id model_id','votes':'context_id judge panel round','ratings':'pair_id judge round'}[k]
                code=(k,*(r[x] for x in cols.split()))
                require(code not in seen,at+' duplicate key')
                seen.add(code)
    groups={}; tasks={};targets=set()
    for r in data['splits'].values():
        design,unit,key,role=(r[x] for x in ('design','unit','target','role'))
        block=(design,r['repeat'],r['fold'])
        require(unit=={'K':'contexts','U':'contexts','T':'texts','L':'items'}[design] and key in data[unit],'split reference')
        require((block,key) not in targets,'multiple assignments')
        targets.add((block,key))
        if role=='excluded':continue
        row=data[unit][key]
        item=data['items'][row['item_id']] if design!='T' else None
        tokens=[]
        if design in ('L','U'):tokens += [('family',item['family']),('lemma',item['lemma'].casefold().replace('ё','е'))]
        if design in ('K','U'):tokens += [(x,row[x]) for x in ('doc','author','duplicate','scene')]
        if design=='T':tokens += [('group',data['people'][row['person_id']]['group_id'])]+[(x,row[x]) for x in ('doc','person_id','duplicate','prompt')]
        for g in tokens:require(groups.setdefault((block,g),role)==role,'leak '+str((block,g)))
        tasks.setdefault(block,{}).setdefault(role,[]).append(item)
    for b,parts in tasks.items():
        require({'train','test'}<=set(parts),'missing train/test')
        if b[0]=='K':
            lk=lambda r:(r['lemma'],r['upos'])
            require({lk(x) for x in parts['test']}<={lk(x) for x in parts['train']},'unseen K lemma')
    plan=json.loads((d/'plan.json').read_text(encoding='utf-8'))
    require(set(plan)==set(DRAFT),'plan keys')
    if locked:
        require(all(v is not None and str(v).strip() for v in plan.values()),'draft')
        require(re.fullmatch('[0-9a-f]{64}',plan['codebook_sha256']),'codebook')
        date.fromisoformat(plan['lock_date'])
        require(bool(tasks),'empty split plan')
        require(plan['model_id']=='none' or plan['model_id'] in data['models'],'model')
        for b in tasks:
            unit={'K':'contexts','U':'contexts','T':'texts','L':'items'}[b[0]]
            require(all((b,i) in targets for i in data[unit]),'incomplete assignments')
    return 'OK: validation only'
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['init','check','lockcheck'])
    parser.add_argument('folder',type=Path)
    args=parser.parse_args()
    if args.action=='init':init(args.folder)
    else:print(validate(args.folder,args.action=='lockcheck'))
