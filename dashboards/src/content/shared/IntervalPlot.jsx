import React from 'react';
import { number, signed } from './format.js';

// Общая числовая шкала для всех строк, с нулевой линией и точными границами.
export function IntervalPlot({rows, unit}) {
  const min = Math.min(0, ...rows.map(row => row.low));
  const max = Math.max(0, ...rows.map(row => row.high));
  const padding = (max-min || 1) * .12;
  const lo = min-padding, hi = max+padding;
  const x = value => 16 + (value-lo)/(hi-lo)*568;
  return <div className="interval-plot" data-reviewed-rows>
    {rows.map(row => <div className="interval-row" key={row.label}>
      <div className="interval-label">{row.label}<span>{signed(row.effect)} {unit}</span></div>
      <svg viewBox="0 0 600 48" role="img" tabIndex={0} aria-label={`${row.label}: ${signed(row.effect)} ${unit}, 95%-й интервал от ${number(row.low,2)} до ${number(row.high,2)}`}>
        <title>{row.label}: {signed(row.effect)} {unit}; 95% ДИ [{number(row.low,3)}; {number(row.high,3)}]</title>
        <line x1={x(0)} x2={x(0)} y1="3" y2="45" className="interval-zero"/>
        <line x1={x(row.low)} x2={x(row.high)} y1="24" y2="24" className="interval-band"/>
        {[row.low,row.high].map((v,i)=><line key={i} x1={x(v)} x2={x(v)} y1="17" y2="31" className="interval-cap"/>)}
        <circle cx={x(row.effect)} cy="24" r="5" className="interval-point"/>
      </svg>
      <div className="interval-value">[{number(row.low,2)}; {number(row.high,2)}]</div>
    </div>)}
    <p className="interval-axis">Пунктир — нулевая разность · {unit}</p>
  </div>;
}
