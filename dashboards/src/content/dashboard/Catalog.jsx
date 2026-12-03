import React, { useState } from 'react';
import { Button, DataComponent, Dropdown, SectionHeader, useDataApp } from '../../data-app-public.jsx';
import { studyViews } from './registry.js';

export function Catalog() {
  const shell = useDataApp();
  const [query, setQuery] = useState('');
  const [status, setStatus] = useState('all');
  const studies = shell.reviewedRows('catalog');
  const visible = studies.filter(study => (status === 'all' || study.status === status) && `${study.title} ${study.topic} ${study.question}`.toLocaleLowerCase('ru').includes(query.toLocaleLowerCase('ru').trim()));
  return <section className="catalog-page">
    <SectionHeader id="research-catalog-title" title="Исследования проекта" filters={<div className="catalog-controls"><label className="catalog-search">Поиск исследования<input type="search" value={query} onChange={event=>setQuery(event.target.value)} placeholder="Название или тема"/></label><Dropdown label="Статус" showLabel value={status} onChange={setStatus} choices={['all','ready','planned']} choiceLabels={{all:'Все',ready:'Готовые',planned:'Запланированные'}}/></div>}/>
    <p className="catalog-count">Готово: {studies.filter(study=>study.status==='ready').length} · В плане: {studies.filter(study=>study.status==='planned').length}</p>
    <div className="catalog-grid">{visible.map(study=><DataComponent key={study.id} id={`catalog-${study.id}`} queryId="catalog" kind="custom" variant="card" title={study.title} displayRows={[study]} sourceRows={[study]}>
      <div className="catalog-meta"><span>{study.phase}</span><span className={`study-status ${study.status}`}>{study.status==='ready'?'Готово':'Запланировано'}</span></div>
      <p className="catalog-topic">{study.topic}</p><p className="catalog-question">{study.question}</p><p className="chart-caption">{study.dataset}</p>
      <Button disabled={study.status!=='ready'||!studyViews[study.id]} onClick={()=>shell.exploreDashboard(study.id,{})}>{study.status==='ready'?'Открыть дашборд':'Результатов пока нет'}</Button>
    </DataComponent>)}</div>
    {!visible.length&&<div className="catalog-empty"><p>По этому запросу исследований нет.</p><Button onClick={()=>{setQuery('');setStatus('all');}}>Сбросить поиск</Button></div>}
  </section>;
}
