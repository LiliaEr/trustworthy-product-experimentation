import studies from '../shared/studies.json';
import { CookieCats } from './studies/CookieCats.jsx';

// Здесь подключаются страницы исследований. Метаданные каталога — в studies.json.
export const studyViews = {'cookie-cats': CookieCats};
export const dashboardTabs = [
  ...studies.filter(study => study.status === 'ready' && studyViews[study.id]).map(study => ({id:study.id,label:study.title,filterIds:[]})),
  {id:'catalog',label:'Все исследования',filterIds:[]},
];
