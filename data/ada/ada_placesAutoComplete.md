# ADA examples for Lift <UX type="placesAutoComplete">

---

## ADA COMPLIANT PATTERN (placesAutoComplete) from app\src\Pages\IB14Request\#index.root.jsx
```jsx
<UX
                                                        id="workAddr"
                                                        type="placesAutoComplete"
                                                        appContextName="employerData.fullWorkAddr"
                                                        required="true"
                                                        showFax={false}
                                                        ariaLabel={Util.getLabelValue('workaddresslbl')}
                                                        labelKey={Util.getLabelValue('workaddresslbl')}
                                                        showPhoneExtNumber={false}
                                                        currentPage={UXPage}
                                                        disabled={!AppContext.model.getValue('isNew')} />
```

---

## ADA COMPLIANT PATTERN (placesAutoComplete) from app\src\Pages\IB14Request\#index.root.jsx
```jsx
<UX
                                                        id="payrollAddr"
                                                        type="placesAutoComplete"
                                                        appContextName="employerData.fullPayrollAddr"
                                                        required="true"
                                                        showFax={false}
                                                        showPhoneExtNumber={false}
                                                        currentPage={UXPage}
                                                        labelKey={Util.getLabelValue('payrolladdresslbl')}
                                                        ariaLabel={Util.getLabelValue('payrolladdresslbl')}
                                                        disabled={!AppContext.model.getValue('isNew')}
                                                    />
```

---

## ADA COMPLIANT PATTERN (placesAutoComplete) from app\src\Pages\IB4Request\#index.root.jsx
```jsx
<UX
                                        id="workAddressInput"
                                        type="placesAutoComplete"
                                        ariaLabel={Util.getLabelValue('workaddresslbl')}
                                        labelKey={Util.getLabelValue('workaddresslbl')}
                                        appContextName="employerData.fullWorkAddr"
                                        required="true"
                                        showFax={false}
                                        showPhoneExtNumber={false}
                                        currentPage={UXPage}
                                        disabled={!AppContext.model.getValue('isNew')}
                                        showMapComponent={AppContext.model.getValue(
                                            'isPayingState',
                                        )}
                                    />
```

---

## ADA COMPLIANT PATTERN (placesAutoComplete) from app\src\Pages\IB4Request\#index.root.jsx
```jsx
<UX
                                        id="payrollAddressInput"
                                        type="placesAutoComplete"
                                        labelKey={Util.getLabelValue('payrolladdresslbl')}
                                        ariaLabel={Util.getLabelValue('payrolladdresslbl')}
                                        appContextName="employerData.fullPayrollAddr"
                                        required="true"
                                        showFax={false}
                                        showPhoneExtNumber={false}
                                        currentPage={UXPage}
                                        disabled={!AppContext.model.getValue('isNew')}
                                        showMapComponent={AppContext.model.getValue(
                                            'isPayingState',
                                        )}
                                    />
```

---

## ADA COMPLIANT PATTERN (placesAutoComplete) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                        type="placesAutoComplete"
                                        appContextName="employerData.fullWorkAddr"
                                        required
                                        ariaLabel={Util.getLabelValue('workaddresslbl')}
                                        labelKey={Util.getLabelValue('workaddresslbl')}
                                        showFax={false}
                                        showPhoneExtNumber={true}
                                        currentPage={UXPage}
                                        showMapComponent={AppContext.model.getValue(
                                            'isPayingState',
                                        )}
                                    />
```

---

## ADA COMPLIANT PATTERN (placesAutoComplete) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                        type="placesAutoComplete"
                                        appContextName="employerData.fullPayrollAddr"
                                        required
                                        showFax={false}
                                        showPhoneExtNumber={true}
                                        currentPage={UXPage}
                                        labelKey={Util.getLabelValue('payrolladdresslbl')}
                                        ariaLabel={Util.getLabelValue('payrolladdresslbl')}
                                        showMapComponent={AppContext.model.getValue(
                                            'isPayingState',
                                        )}
                                    />
```