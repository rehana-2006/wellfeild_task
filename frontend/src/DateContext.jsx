import React, { createContext, useContext, useState } from 'react';

const DateContext = createContext();

export function DateProvider({ children }) {
  const [startDate, setStartDate] = useState('');
  const [endDate, setEndDate] = useState('');

  const clearDates = () => {
    setStartDate('');
    setEndDate('');
  };

  return (
    <DateContext.Provider value={{ startDate, setStartDate, endDate, setEndDate, clearDates }}>
      {children}
    </DateContext.Provider>
  );
}

export function useDate() {
  const context = useContext(DateContext);
  if (!context) {
    throw new Error('useDate must be used within a DateProvider');
  }
  return context;
}
