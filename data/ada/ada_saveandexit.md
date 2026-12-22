# ADA examples for Lift <UX type="saveandexit">

---

## ADA FIX (saveandexit) from app/src/Pages/TRAContinuedClaim/TRAInitialQuesAbleandAvailWaive/#index.root.jsx
BEFORE:
```jsx
                                errormessages={{ required: 'common_mandatory_validation' }}></UX>
                        </UX>
                        <UX
                            linkWith="available"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('availableforworkaria') + ' ' + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section">
                                <UX type="para" labelKey="tooltip2">
                                    {' '}
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="row">
                        <UX
                            type="saveandexit"
                            arialabel={Util.getLabelValue('saveandexitbtn') + ' ' + Util.getLabelValue('ableavailablequestionheader')}
```
AFTER (ADA compliant):
```jsx
                                errormessages={{ required: 'common_mandatory_validation' }}></UX>
                        </UX>
                        <UX
                            linkWith="available"
                            position="top"
                            type="tooltip"
                            labelKey="tooltip2"
                            ariaLabel={Util.getLabelValue('availableforworkaria') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('tooltip2')}
                            tooltipIcon="fa fa-info-circle">
                        </UX>
                    </UX>
                    <UX type="row">
                        <UX
                            type="saveandexit"
                            arialabel={Util.getLabelValue('saveandexitbtn') + ' ' + Util.getLabelValue('ableavailablequestionheader')}
```

---

## ADA FIX (saveandexit) from app/src/Pages/DUAContinuedClaim/DUAWaiveCurrentWeek/#index.root.jsx
BEFORE:
```jsx
                            satDate: AppContext.model.getValue('satDate'),
                            fieldName: Util.getLabelValue('waivecurrentweekinlbl')
                        }}
                        errormessages={{
                            required: 'common_mandatory_validation',
                        }}></UX>
                </UX>
            </UX>
            <UX type="column">
                <UX type="row" className="button-group-right-aligned">
                    <UX
                        type="saveandexit"
```
AFTER (ADA compliant):
```jsx
                            satDate: AppContext.model.getValue('satDate'),
                            fieldName: Util.getLabelValue('waivecurrentweekinlbl')
                        }}
                        errormessages={{
                            required: 'common_mandatory_validation',
                        }}></UX>
                    <UX
                        linkWith="waiveweek"
                        position="top"
                        type="tooltip"
                        ariaLabel={Util.getLabelValue('waivecurrentweekinlbl') + Util.getLabelValue('tooltip')}
                        tooltipIcon="fa fa-info-circle"
                        labelKey="waivecurrentweekintooltiplbl">
                    </UX>
                </UX>
            </UX>
            <UX type="column">
                <UX type="row" className="button-group-right-aligned">
                    <UX
                        type="saveandexit"
```

---

## ADA COMPLIANT PATTERN (saveandexit) from app\src\Pages\ReactivateAccount\EmploymentDetails\FederalEmploymentDetails\#Index.root.jsx
```jsx
<UX
                                type="saveandexit"
                                onClickSaveAndExit={redirectToAddEmptSaveExit}
                                onClickPrevious={handlePreviousClicked}
                                onClickNext={addEmprHandler}
                                isDisabled={isEmploymentinfoNextDisabled}
                                aria-label="Form navigation buttons">
```