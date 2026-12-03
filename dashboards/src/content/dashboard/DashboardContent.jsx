import React from 'react';
import { useDashboardTabs } from '../../data-app-public.jsx';
import { dashboardTabs, studyViews } from './registry.js';
import { Catalog } from './Catalog.jsx';
import './dashboard.css';

export function DashboardContent() {
  const {activeTabId} = useDashboardTabs(dashboardTabs);
  const Study = studyViews[activeTabId];
  return Study ? <Study/> : <Catalog/>;
}
