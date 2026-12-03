export const number = (value, digits = 0) => new Intl.NumberFormat('ru-RU', {minimumFractionDigits: digits, maximumFractionDigits: digits}).format(value);
export const signed = (value, digits = 2) => `${value > 0 ? '+' : ''}${number(value, digits)}`;
export const percent = value => `${number(value * 100, 2)}%`;
export const groupNames = {gate_30: 'Барьер 30', gate_40: 'Барьер 40'};
export const metricNames = {retention_1: 'Удержание D1', retention_7: 'Удержание D7', sum_gamerounds: 'Раунды на игрока'};
export const scenarioNames = {all_players: 'Все наблюдения', exclude_global_max: 'Без максимума', pooled_p99_winsorization: 'Общий p99'};
