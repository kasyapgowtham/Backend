# ADA examples for Lift <UX type="tooltip">

---

## ADA FIX (tooltip) from app/src/Pages/ReactivateAccount/EmploymentDetails/InStateEmploymentDetails/#index.root.jsx
BEFORE:
```jsx
                                errormessages={{ required: 'common_mandatory_validation' }}
                                ref-table="YESNO"></UX>
                            <UX
                                linkWith="SeverencePay"
                                position="top"
                                type="tooltip"
                                labelKey="severencepaytooltip"
                                ariaLabel={Util.getLabelValue('SeverencePay') + ' ' + Util.getLabelValue('tooltip') + ' ' + stripHtmlTags(Util.getLabelValue('severencepaytooltip'))}
                                tooltipIcon="fa fa-info-circle">
                            </UX>
                        </UX>

                        <UX type="row">
                            <UX
                                id="LieuofnoticeYesNo"
                                labelKey="lieuofnotice"
                                model="emprSave.eligibilityQuestionViewModel.seprEmpIn"
                                radioStyle="radio"
                                type="radioGroup"
```
AFTER (ADA compliant):
```jsx
                                errormessages={{ required: 'common_mandatory_validation' }}
                                ref-table="YESNO"></UX>
                            <UX
                                linkWith="SeverencePay"
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('SeverencePay') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('severencepaytooltip')}
                                tooltipIcon="fa fa-info-circle"
                                tooltipContent={
                                    <div>
                                        <p>{Util.getLabelValue('severencepaytooltiphead')}</p>
                                        <p>{Util.getLabelValue('severencepaytooltip')}</p>

                                    </div>
                                }></UX>
                        </UX>


                        <UX type="row" className="eligibleQuestions">
                            <UX
                                id="LieuofnoticeYesNo"
                                labelKey="lieuofnotice"
                                model="emprSave.eligibilityQuestionViewModel.seprEmpIn"
                                radioStyle="radio"
                                type="radioGroup"
```

---

## ADA FIX (tooltip) from app/src/Pages/DUA/IdentifyAffectedEmployment/#index.root.jsx
BEFORE:
```jsx
                                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                    </UX>
                                </UX>

                            </UX>
                        </UX>
                        <UX type="row">
                            <UX
                                type="para"
                                labelKey="verifyworkstatuspara"
                                id="independentcontractor"></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('verifyworkstatuspara') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('independentcontractortooltip')}
                                labelKey="independentcontractortooltip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
                        </UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                    </UX>
                                </UX>

                            </UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
                        </UX>
                        <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Extensions/EmployedWithMilitaryService/#index.root.jsx
BEFORE:
```jsx
                                type="section"
                                sectionType="span"
                                ariaLabel={Util.getLabelValue('active')}
                                labelKey="active"></UX>

                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={`${Util.getLabelValue('tooltip')} ${Util.getLabelValue('activedutytooltip')}`}
                                linkWith="Active"
                                triggerOn="mouseenter focus click"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
                            sectionType="span"
                            id="actvi"
                            labelKey="currentlyreside"></UX>

                        <UX
                            type="section"
                            className="d-inline"
                            sectionType="span"
```
AFTER (ADA compliant):
```jsx
                                type="section"
                                sectionType="span"
                                ariaLabel={Util.getLabelValue('active')}
                                labelKey="active"></UX>

                        </UX>
                        <UX type="section" sectionType="span" id="activeDutyTooltip">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={Util.getLabelValue('activedutytooltip') || ''}
                                linkWith="Active"
                                triggerOn="mouseenter focus click"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
                            sectionType="span"
                            id="currentlyReside"
                            labelKey="currentlyreside"></UX>

                        <UX
                            type="section"
                            className="d-inline"
                            sectionType="span"
```

---

## ADA FIX (tooltip) from app/src/Pages/ManageDept/MakePayment/#Index.root.jsx
BEFORE:
```jsx
                                {formatAmount(AppContext.model.getValue('amountDue'))}
                            </UX>
                            <UX
                                selector="#amountDue"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('amountDue') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('amountDueToolTip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="amountDueToolTip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="text"
                                labelKey="pmtAmt"
```
AFTER (ADA compliant):
```jsx
                                {formatAmount(AppContext.model.getValue('amountDue'))}
                            </UX>
                            <UX
                                selector="#amountDue"
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('amountDue') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('amountDueToolTip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="amountDueToolTip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="text"
                                labelKey="pmtAmt"
```

---

## ADA FIX (tooltip) from app/src/Pages/PUA/PUAEmploymentDetails/#index.root.jsx
BEFORE:
```jsx
                                    labelSubstituteText={labelErrors.translate('incareof')}></UX>
                                <UX
                                    linkWith="incareof"
                                    position="top"
                                    type="tooltip"
                                    labelKey="InCareOfTooltip"
                                    ariaLabel={ Util.getLabelValue('incareof') + ' ' + Util.getLabelValue('tooltip')+ ' '+Util.getLabelValue('InCareOfTooltip')}
                                    tooltipIcon="fa fa-info-circle">
                                  
                                </UX>
                            </UX>

                            <UX type="column" className="form-field-margin-left">
                                <UX
                                    type="text"
```
AFTER (ADA compliant):
```jsx
                                    labelSubstituteText={labelErrors.translate('incareof')}></UX>
                                <UX
                                    linkWith="incareof"
                                    position="top"
                                    type="tooltip"
                                    labelKey="InCareOfTooltip"
                                    ariaLabel={Util.getLabelValue('incareof') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('InCareOfTooltip')}
                                    tooltipIcon="fa fa-info-circle">

                                </UX>
                            </UX>

                            <UX type="column" className="form-field-margin-left">
                                <UX
                                    type="text"
```

---

## ADA FIX (tooltip) from app/src/Pages/RTAA/TaxWithHoldingOptions/#index.root.jsx
BEFORE:
```jsx
                            sectionType="span"
                            labelKey="incometaxlabel"></UX>
                        <UX
                            linkWith="incometax"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('incometaxTooltiplabel')+ ' ' + Util.getLabelValue('tooltip')+ ' ' + Util.getLabelValue('incometaxtooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="incometaxtooltip"></UX>
                    </UX>
                    <UX type="para" labelKey="taxchoicetext" />
                    <UX type="row">
                        <UX
```
AFTER (ADA compliant):
```jsx
                            sectionType="span"
                            labelKey="incometaxlabel"></UX>
                        <UX
                            linkWith="incometax"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('incometaxTooltiplabel') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('incometaxtooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="incometaxtooltip"></UX>
                    </UX>
                    <UX type="para" labelKey="taxchoicetext" />
                    <UX type="row">
                        <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/AccountMaintenance/TreasuryTaxRegistration/#Index.root.jsx
BEFORE:
```jsx
                                id="salestax"
                                header-size="2"
                                labelKey="salestax"></UX>
                            <UX
                                selector="#salestaxtooltip"
                                position="top"
                                ariaLabel={ Util.getLabelValue('adasalestaxtooltip')}
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="salestaxtooltip"></UX>
                            </UX>
                        </UX>

```
AFTER (ADA compliant):
```jsx
                                id="salestax"
                                header-size="2"
                                labelKey="salestax"></UX>
                            <UX
                                selector="#salestaxtooltip"
                                position="top"
                                ariaLabel={Util.getLabelValue('adasalestaxtooltip')}
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="salestaxtooltip"></UX>
                            </UX>
                        </UX>

```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/AccountMaintenance/TreasuryTaxRegistration/#Index.root.jsx
BEFORE:
```jsx
                            />

                            <UX
                                selector="#estsalestaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('adaestsalestaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estsalestaxtooltip"></UX>
                            </UX>
                        </UX>

                        <UX type="row" className="mt-3">
```
AFTER (ADA compliant):
```jsx
                            />

                            <UX
                                selector="#estsalestaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('adaestsalestaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estsalestaxtooltip"></UX>
                            </UX>
                        </UX>

                        <UX type="row" className="mt-3">
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/AccountMaintenance/TreasuryTaxRegistration/#Index.root.jsx
BEFORE:
```jsx
                                id="retirementwithholding"
                                labelKey="retirementwithholding"></UX>
                            <UX
                                selector="#retirementwithholdingtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('adawithholdingtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="retirementwithholdingtooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row">
                            <UX
```
AFTER (ADA compliant):
```jsx
                                id="retirementwithholding"
                                labelKey="retirementwithholding"></UX>
                            <UX
                                selector="#retirementwithholdingtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('adawithholdingtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="retirementwithholdingtooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row">
                            <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/AccountMaintenance/TreasuryTaxRegistration/#Index.root.jsx
BEFORE:
```jsx
                                disabled={AppContext.model.getValue('isDisable3')}
                            />
                            <UX
                                selector="#estwithholdingtaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('adaestwithholdingtaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estwithholdingtaxtooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="d-inline">
                            <UX type="header" header-size="2" labelKey="annualgrossreceipts"></UX>
```
AFTER (ADA compliant):
```jsx
                                disabled={AppContext.model.getValue('isDisable3')}
                            />
                            <UX
                                selector="#estwithholdingtaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('adaestwithholdingtaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estwithholdingtaxtooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="d-inline">
                            <UX type="header" header-size="2" labelKey="annualgrossreceipts"></UX>
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/FieldAudit/ConductFieldAudit/EAuditVerification/FileUploadScreen.jsx
BEFORE:
```jsx
                        <UX type="para" labelKey="formw2" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#w2"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('tooltipf2')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="formw2tooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="formw3" className="tooltipLabel mb-0"></UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                        <UX type="para" labelKey="formw2" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#w2"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('tooltipf2')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="formw2tooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="formw3" className="tooltipLabel mb-0"></UX>
                        <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/FieldAudit/ConductFieldAudit/EAuditVerification/FileUploadScreen.jsx
BEFORE:
```jsx
                        <UX type="para" labelKey="acr" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#acr"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('tooltipacr')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="acrtooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="bs" className="tooltipLabel mb-0"></UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                        <UX type="para" labelKey="acr" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#acr"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('tooltipacr')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="acrtooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="bs" className="tooltipLabel mb-0"></UX>
                        <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/FieldAudit/ConductFieldAudit/EAuditVerification/FileUploadScreen.jsx
BEFORE:
```jsx
                        <UX type="para" labelKey="pcr" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#pcr"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('tooltippcr')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="pcrtooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="cd" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#cd"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('tooltipcd')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="cdtooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="coa" className="tooltipLabel mb-0"></UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                        <UX type="para" labelKey="pcr" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#pcr"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('tooltippcr')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="pcrtooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="cd" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#cd"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('tooltipcd')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="cdtooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="coa" className="tooltipLabel mb-0"></UX>
                        <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/FieldAudit/ConductFieldAudit/EAuditVerification/FileUploadScreen.jsx
BEFORE:
```jsx
                        <UX type="para" labelKey="llcoa" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#fllcoa"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('tooltipfllcoa')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="fllcoatooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="mvf" className="tooltipLabel mb-0"></UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                        <UX type="para" labelKey="llcoa" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#fllcoa"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('tooltipfllcoa')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="fllcoatooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="mvf" className="tooltipLabel mb-0"></UX>
                        <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/FieldAudit/ConductFieldAudit/EAuditVerification/FileUploadScreen.jsx
BEFORE:
```jsx
                        <UX type="para" labelKey="is" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#fis"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('tooltipfis')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="fistooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="balances" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#fbalances"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('tooltipfbalances')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="fbalancestooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="pal" className="tooltipLabel mb-0"></UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                        <UX type="para" labelKey="is" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#fis"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('tooltipfis')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="fistooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="balances" className="tooltipLabel mb-0"></UX>
                        <UX
                            selector="#fbalances"
                            className="textINPRColor"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('tooltipfbalances')}
                            tooltipIcon="fa fa-info-circle">
                            <UX type="section" labelKey="fbalancestooltip"></UX>
                        </UX>

                        <UX type="para" labelKey="pal" className="tooltipLabel mb-0"></UX>
                        <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/Search/OwnerOfficerSearch/#Index.root.jsx
BEFORE:
```jsx
                        <UX type="section" labelKey="lNameTooltip" className="text-left"></UX>
                        <UX
                            selector="#lName"
                            linkWith="lNameCont"
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('tooltiplabel2')}
                            createNewOptions={{ interactive: true }}
                            tooltipIcon="fa fa-info-circle"
                        >
                            <UX type="section" labelKey="tooltip"></UX>
                        </UX>
                    </UX>
```
AFTER (ADA compliant):
```jsx
                        <UX type="section" labelKey="lNameTooltip" className="text-left"></UX>
                        <UX
                            selector="#lName"
                            linkWith="lNameCont"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('tooltiplabel2')}
                            createNewOptions={{ interactive: true }}
                            tooltipIcon="fa fa-info-circle"
                        >
                            <UX type="section" labelKey="tooltip"></UX>
                        </UX>
                    </UX>
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/TPS/Workplan/Workplan.jsx
BEFORE:
```jsx
                        : ''
                }>
                <UX
                    linkWith={`ExpandedSampleSizes${index}`}
                    position="top"
                    type="tooltip"
                    ariaLabel={ Util.getLabelValue('tooltiplabel')}
                    tooltipIcon="fa fa-exclamation-circle"
                    toolTipclassName="workplan-tooltip"
                    addAhead={true}
                    showIf={
                        AppContext.model.getValue(
                            `datatableCollection[${index}].expandedSampleSizeError`,
```
AFTER (ADA compliant):
```jsx
                        : ''
                }>
                <UX
                    linkWith={`ExpandedSampleSizes${index}`}
                    position="top"
                    type="tooltip"
                    ariaLabel={Util.getLabelValue('tooltiplabel')}
                    tooltipIcon="fa fa-exclamation-circle"
                    toolTipclassName="workplan-tooltip"
                    addAhead={true}
                    showIf={
                        AppContext.model.getValue(
                            `datatableCollection[${index}].expandedSampleSizeError`,
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/TPS/Workplan/Workplan.jsx
BEFORE:
```jsx
            <div id={`universeDateTo` + index + `_div`}>
                <UX
                    linkWith={`UniverseDateTo${index}`}
                    position="top"
                    className="required"
                    type="tooltip"
                    ariaLabel={ Util.getLabelValue('tooltiplabel2')}
                    tooltipIcon="fa fa-exclamation-circle"
                    toolTipclassName="workplan-tooltip"
                    addAhead={true}
                    showIf={this.showTooltip(index, 'universeDateToError')}>
                    <UX type="section">
                        {AppContext.model.getValue(`showError[${index}].universeDateToError`)}
```
AFTER (ADA compliant):
```jsx
            <div id={`universeDateTo` + index + `_div`}>
                <UX
                    linkWith={`UniverseDateTo${index}`}
                    position="top"
                    className="required"
                    type="tooltip"
                    ariaLabel={Util.getLabelValue('tooltiplabel2')}
                    tooltipIcon="fa fa-exclamation-circle"
                    toolTipclassName="workplan-tooltip"
                    addAhead={true}
                    showIf={this.showTooltip(index, 'universeDateToError')}>
                    <UX type="section">
                        {AppContext.model.getValue(`showError[${index}].universeDateToError`)}
```

---

## ADA FIX (tooltip) from app/src/Pages/Extensions/EmployedWithMilitaryService/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={`${Util.getLabelValue('active')} ${Util.getLabelValue('tooltip')} ${Util.getLabelValue('activedutytooltip')}`}
                                linkWith="Active"
                                triggerOn="mouseenter focus click"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
```
AFTER (ADA compliant):
```jsx
                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={`${Util.getLabelValue('tooltip')} ${Util.getLabelValue('activedutytooltip')}`}
                                linkWith="Active"
                                triggerOn="mouseenter focus click"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
```

---

## ADA FIX (tooltip) from app/src/Pages/Extensions/EmployedWithMilitaryService/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={`${Util.getLabelValue('active')} ${Util.getLabelValue('tooltip')}`}
                                linkWith="Active"
                                triggerOn="mouseenter focus click"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
```
AFTER (ADA compliant):
```jsx
                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={`${Util.getLabelValue('active')} ${Util.getLabelValue('tooltip')} ${Util.getLabelValue('activedutytooltip')}`}
                                linkWith="Active"
                                triggerOn="mouseenter focus click"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
```

---

## ADA FIX (tooltip) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                    <UX type="row" className="mt-3 pl-2">
                        <UX
                            type="header"
                            id="weekCert"
                            size="2"
                            labelKey="weeklycertificationslbl"></UX>
                        <UX
                            linkWith="weekCert"
                            position="top"
                            ariaLabel={Util.getLabelValue('weeklycertificationslbl') + Util.getLabelValue('tooltip') + Util.getLabelValue('weeklycertificationtooltiplbl')}
                            type="tooltip"
                            tooltipIcon="fa fa-info-circle remove-background-color"
                            labelKey="weeklycertificationtooltiplbl"></UX>
                    </UX>
                    <UX type="row" className="pl-2">
                        <UX type="column" className="col-xl-12 col-lg-12 col-md-12 col-12 pl-0">
                            <UX id="tabbed_section_1" type="tabbedSection">
                                <UX tabTitleKey="all" type="tabPanel">
                                    <UX
                                        id="claimanthome-weeklycertificationdatatable-tabb"
```
AFTER (ADA compliant):
```jsx
                    <UX type="row" className="mt-3 pl-2">
                        <UX
                            type="header"
                            id="weekCert"
                            size="2"
                            labelKey="weeklycertificationslbl"></UX>
                    </UX>
                    <UX type="row" className="col-md-8  mt-6">
                            <UX
                            type="para"
                            labelKey="weeklycertificationtooltiplbl"></UX>
                        </UX>
                    <UX type="row" className="pl-2">
                        <UX type="column" className="col-xl-12 col-lg-12 col-md-12 col-12 pl-0">
                            <UX id="tabbed_section_1" type="tabbedSection">
                                <UX tabTitleKey="all" type="tabPanel">
                                    <UX
                                        id="claimanthome-weeklycertificationdatatable-tabb"
```

---

## ADA FIX (tooltip) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                                ' col-12 col-sm-6 col-md-3 mb-3  center-box'
                            }>
                            <UX type="row" className="center-box">
                                <UX
                                    linkWith="selfEmployedIn"
                                    position="top"
                                    ariaLabel={Util.getLabelValue('registerForWorkLbl') + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltiptwo')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-selfemp"
                                    labelKey="tooltiptwo"></UX>
                                <UX
                                    id="addressbook"
```
AFTER (ADA compliant):
```jsx
                                ' col-12 col-sm-6 col-md-3 mb-3  center-box'
                            }>
                            <UX type="row" className="center-box">
                                <UX
                                    linkWith="selfEmployedIn"
                                    position="top"
                                    ariaLabel={(AppContext.model.getValue('claimantDetail.waiverAct') === 'Y' ||
                                        isEmptyOrUndefined(
                                            AppContext.model.getValue('claimantDetail.worksRegDate'),
                                        )) ?
                                        Util.getLabelValue('registerForWorkLbl') + " completed " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltiptwo') : Util.getLabelValue('registerForWorkLbl') + " Under review " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltiptwo')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-selfemp"
                                    labelKey="tooltiptwo"></UX>
                                <UX
                                    id="addressbook"
```

---

## ADA FIX (tooltip) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                                ' col-12 col-sm-6 col-md-3 mb-3  center-box'
                            }>
                            <UX type="row" className="center-box">
                                <UX
                                    linkWith="thirdtooltip"
                                    position="top"
                                    ariaLabel={Util.getLabelValue('certifyForBenefitsLbl') + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipthree')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-third"
                                    labelKey="tooltipthree"></UX>
                                <UX
                                    id="fileclaimant"
```
AFTER (ADA compliant):
```jsx
                                ' col-12 col-sm-6 col-md-3 mb-3  center-box'
                            }>
                            <UX type="row" className="center-box">
                                <UX
                                    linkWith="thirdtooltip"
                                    position="top"
                                    ariaLabel={AppContext.model.getValue('isRequestBenifitsEnabled') ?
                                        Util.getLabelValue('certifyForBenefitsLbl') + " Under Review " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipthree') : Util.getLabelValue('certifyForBenefitsLbl') + " Completed " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipthree')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-third"
                                    labelKey="tooltipthree"></UX>
                                <UX
                                    id="fileclaimant"
```

---

## ADA FIX (tooltip) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                                ' col-12 col-sm-6 col-md-3 mb-3  center-box'
                            }>
                            <UX type="row" className="center-box">
                                <UX
                                    linkWith="fouthtooltip"
                                    position="top"
                                    ariaLabel={Util.getLabelValue('claimInReviewLbl') + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipfour')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-fourth"
                                    labelKey="tooltipfour"></UX>
                                <UX
                                    id="fauser"
```
AFTER (ADA compliant):
```jsx
                                ' col-12 col-sm-6 col-md-3 mb-3  center-box'
                            }>
                            <UX type="row" className="center-box">
                                <UX
                                    linkWith="fouthtooltip"
                                    position="top"
                                    ariaLabel={AppContext.model.getValue('issuedtailstable')?.length > 0 ||
                                        AppContext.model.getValue('openWorkitems')?.length > 0 ?
                                        Util.getLabelValue('claimInReviewLbl') + " Under Review " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipfour') : Util.getLabelValue('claimInReviewLbl') + " Completed " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipfour')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-fourth"
                                    labelKey="tooltipfour"></UX>
                                <UX
                                    id="fauser"
```

---

## ADA FIX (tooltip) from app/src/Pages/Extensions/EmploymentDetails/OutOfStateEmploymentDetails/#Index.root.jsx
BEFORE:
```jsx
                            </UX>
                            <UX
                                linkWith="PaymentsYesNo"
                                position="top"
                                type="tooltip"
                                labelKey="paymentstooltip"
                                ariaLabel="{Util.getLabelValue('tooltip') + ', ' + Util.getLabelValue('paymentstooltip')}"
                                tooltipIcon="fa fa-info-circle"
                                >
                            </UX>
                        </UX>
                        <UX
                            type="row"
```
AFTER (ADA compliant):
```jsx
                            </UX>
                            <UX
                                linkWith="PaymentsYesNo"
                                position="top"
                                type="tooltip"
                                labelKey="paymentstooltip"
                                ariaLabel={Util.getLabelValue('tooltip') + ', ' + Util.getLabelValue('paymentstooltip')}
                                tooltipIcon="fa fa-info-circle"
                                >
                            </UX>
                        </UX>
                        <UX
                            type="row"
```

---

## ADA FIX (tooltip) from app/src/Pages/Extensions/EmployedWithMilitaryService/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('activedutytooltip')}
                                linkWith="Active"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
                            sectionType="span"
                            id="actvi"
```
AFTER (ADA compliant):
```jsx
                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={`${Util.getLabelValue('active')} ${Util.getLabelValue('tooltip')}`}
                                linkWith="Active"
                                triggerOn="mouseenter focus click"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
                            sectionType="span"
                            id="actvi"
```

---

## ADA FIX (tooltip) from app/src/Pages/Extensions/EmploymentDetails/InStateEmploymentDetails/#Index.root.jsx
BEFORE:
```jsx
                                        'EmploymentStartDateError',
                                    )}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptBgDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentStartDate') + ' '
                                        + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('EmptBgDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptBgDtTooltip"></UX>
                            </UX>
                            <UX type="column" md="6">
                                <UX
```
AFTER (ADA compliant):
```jsx
                                        'EmploymentStartDateError',
                                    )}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    linkWith="EmptBgDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentStartDateError') + ' '
                                        + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('EmptBgDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptBgDtTooltip"></UX>
                            </UX>
                            <UX type="column" md="6">
                                <UX
```

---

## ADA FIX (tooltip) from app/src/Pages/Extensions/EmploymentDetails/InStateEmploymentDetails/#Index.root.jsx
BEFORE:
```jsx
                                        'EmploymentEndDateError',
                                    )}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptEndDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentEndDate') + ' '
                                        + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('EmptEndDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptEndDtTooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pb-3">
```
AFTER (ADA compliant):
```jsx
                                        'EmploymentEndDateError',
                                    )}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    linkWith="EmptEndDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentEndDateError') + ' '
                                        + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('EmptEndDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptEndDtTooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pb-3">
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/Appeals/NewAppeal/RequestInformation/#Index.root.jsx
BEFORE:
```jsx
                                    labelKey="uploadAttachment"
                                    model="document"></UX>
                                <UX
                                    linkWith="letterIdtooltip"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={ Util.getLabelValue('tooltiplabel')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="tooltipletterid"></UX>
                                <GenericFileUpload
                                    className="pt-150"

                                    labelKey="choose"
```
AFTER (ADA compliant):
```jsx
                                    labelKey="uploadAttachment"
                                    model="document"></UX>
                                <UX
                                    linkWith="letterIdtooltip"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('tooltiplabel')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="tooltipletterid"></UX>
                                <GenericFileUpload
                                    className="pt-150"

                                    labelKey="choose"
```

---

## ADA FIX (tooltip) from app/src/Pages/Extensions/EmployedWithMilitaryService/#index.root.jsx
BEFORE:
```jsx
                                ariaLabel={Util.getLabelValue('active')}
                                labelKey="active"></UX>

                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                createNewOptions={{ "tabIndex": "0" }}
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={Util.getLabelValue('active') + ' '
                                    + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('activedutytooltip')}
                                linkWith="Active"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
                            sectionType="span"
```
AFTER (ADA compliant):
```jsx
                                ariaLabel={Util.getLabelValue('active')}
                                labelKey="active"></UX>

                        </UX>
                        <UX type="section" sectionType="span" id="actvi">
                            <UX
                                position="top"
                                type="tooltip"
                                labelKey="activedutytooltip"
                                ariaLabel={Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('activedutytooltip')}
                                linkWith="Active"
                                tooltipIcon="fa fa-info-circle"></UX>
                        </UX>
                        <UX
                            type="section"
                            sectionType="span"
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/Appeals/NewAppeal/StaffRequestInfomation/#Index.root.jsx
BEFORE:
```jsx
                                    labelKey="uploadAttachment"
                                    model="document"></UX>
                                <UX
                                    linkWith="letterIdtooltip"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={ Util.getLabelValue('tooltiplabel')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="tooltipletterid"></UX>
                                <GenericFileUpload
                                    className="pt-150"
                                    labelKey="choose"
                                    model="fileUpload" id="choosebutton"
```
AFTER (ADA compliant):
```jsx
                                    labelKey="uploadAttachment"
                                    model="document"></UX>
                                <UX
                                    linkWith="letterIdtooltip"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('tooltiplabel')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="tooltipletterid"></UX>
                                <GenericFileUpload
                                    className="pt-150"
                                    labelKey="choose"
                                    model="fileUpload" id="choosebutton"
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/EmployerHome/#Index.root.jsx
BEFORE:
```jsx
            <UX type="column" className="text-right expandclass d-flex justify-content-end">
                <UX
                    selector="#tpaTooltip"
                    position="top"
                    type="tooltip"
                    tooltipIcon="fa fa-info-circle"
                    ariaLabel={ Util.getLabelValue('tooltiplabel')}
                    >
                    <UX type="section" labelKey="tpaTooltip"></UX>
                </UX>
                <UX type="section" id={`TPA - ${stateId}`} sectionType="span" className="align-self-center tooltipmanipulation">
                    <UX
                        type="hyperLink"
                        id="TPAtooltip"
```
AFTER (ADA compliant):
```jsx
            <UX type="column" className="text-right expandclass d-flex justify-content-end">
                <UX
                    selector="#tpaTooltip"
                    position="top"
                    type="tooltip"
                    tooltipIcon="fa fa-info-circle"
                    ariaLabel={Util.getLabelValue('tooltiplabel')}
                >
                    <UX type="section" labelKey="tpaTooltip"></UX>
                </UX>
                <UX type="section" id={`TPA - ${stateId}`} sectionType="span" className="align-self-center tooltipmanipulation">
                    <UX
                        type="hyperLink"
                        id="TPAtooltip"
```

---

## ADA FIX (tooltip) from app/src/Pages/Revenue/EmployerHome/#Index.root.jsx
BEFORE:
```jsx
                                showIf={!Lift.Application.Security.getProfile().isRecentEmployer}
                            ></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('tooltiplabel1')}
                                labelKey="recentacctmsg"
                                tooltipIcon="fa fa-info-circle"></UX></UX>


                    </UX>
                </UX>
```
AFTER (ADA compliant):
```jsx
                                showIf={!Lift.Application.Security.getProfile().isRecentEmployer}
                            ></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('tooltiplabel1')}
                                labelKey="recentacctmsg"
                                tooltipIcon="fa fa-info-circle"></UX></UX>


                    </UX>
                </UX>
```

---

## ADA FIX (tooltip) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
                                labelKey="erngDedct"
                            />
                            <UX
                                selector={`#earn_${deductions[appConstants.zero].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('erngDedct') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="earnDedToolTip"
                            />
                        </UX>
                        <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                            <UX type="para" className="align-content-sm-end">
```
AFTER (ADA compliant):
```jsx
                                labelKey="erngDedct"
                            />
                            <UX
                                selector={`#earn_${deductions[appConstants.zero].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('erngDedct') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="earnDedToolTip"
                            />
                        </UX>
                        <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                            <UX type="para" className="align-content-sm-end">
```

---

## ADA FIX (tooltip) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
                                labelKey="othrdedctincm"
                            />
                            <UX
                                selector={`#othr_${deductions[appConstants.one].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('othrdedctincm') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="otrDedIncmToolTip"></UX>
                        </UX>
                        <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                            <UX type="para" className="align-content-sm-end">
                                {deductions[appConstants.one].deductionSign}
```
AFTER (ADA compliant):
```jsx
                                labelKey="othrdedctincm"
                            />
                            <UX
                                selector={`#othr_${deductions[appConstants.one].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('othrdedctincm') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="otrDedIncmToolTip"></UX>
                        </UX>
                        <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                            <UX type="para" className="align-content-sm-end">
                                {deductions[appConstants.one].deductionSign}
```

---

## ADA FIX (tooltip) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
                                labelKey="denialPrd"
                            />
                            <UX
                                selector={`#dnlp_${deductions[appConstants.three].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('denialPrd') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="denialPrdToolTip"></UX>
                        </UX>
                        <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                            <UX type="para" className="align-content-sm-end">
                                {deductions[appConstants.three]?.deductionSign}
```
AFTER (ADA compliant):
```jsx
                                labelKey="denialPrd"
                            />
                            <UX
                                selector={`#dnlp_${deductions[appConstants.three].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('denialPrd') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="denialPrdToolTip"></UX>
                        </UX>
                        <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                            <UX type="para" className="align-content-sm-end">
                                {deductions[appConstants.three]?.deductionSign}
```

---

## ADA FIX (tooltip) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
                                labelKey="noEntitlement"
                            />
                            <UX
                                selector={`#nelp_${deductions[appConstants.four].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('noEntitlement') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="noEntitlementToolTip"></UX>
                        </UX>
                        <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                            <UX type="para" className="align-content-sm-end">
                                {deductions[appConstants.four].deductionSign}
```
AFTER (ADA compliant):
```jsx
                                labelKey="noEntitlement"
                            />
                            <UX
                                selector={`#nelp_${deductions[appConstants.four].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('noEntitlement') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="noEntitlementToolTip"></UX>
                        </UX>
                        <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                            <UX type="para" className="align-content-sm-end">
                                {deductions[appConstants.four].deductionSign}
```

---

## ADA FIX (tooltip) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
                        />
                        <UX
                            selector={`#workshare_${deductions[Lift.Application.AppConstants.zero].$id
                                }`}
                            position="top"
                            type="tooltip"
                            ariaLabel={ Util.getLabelValue('workShareDedct') + ' ' + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="workShareDedToolTip"></UX>
                    </UX>
                    <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                        <UX type="para" className="align-content-sm-end">
                            {deductions[Lift.Application.AppConstants.zero].deductionSign}
```
AFTER (ADA compliant):
```jsx
                        />
                        <UX
                            selector={`#workshare_${deductions[Lift.Application.AppConstants.zero].$id
                                }`}
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('workShareDedct') + ' ' + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="workShareDedToolTip"></UX>
                    </UX>
                    <UX type="column" className="pl-2 col-12 ux-col-sm-2">
                        <UX type="para" className="align-content-sm-end">
                            {deductions[Lift.Application.AppConstants.zero].deductionSign}
```

---

## ADA FIX (tooltip) from app/src/Pages/ReactivateAccount/EmploymentDetails/InStateEmploymentDetails/#index.root.jsx
BEFORE:
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptBgDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={ Util.getLabelValue('EmploymentStartDate') + ' ' + Util.getLabelValue('tooltip')+ ' ' + Util.getLabelValue('EmptBgDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptBgDtTooltip"></UX>
                            </UX>
                            <UX type="column" md="6">
                                <UX
                                    id="EmptEndDt"
```
AFTER (ADA compliant):
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptBgDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentStartDate') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('EmptBgDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptBgDtTooltip"></UX>
                            </UX>
                            <UX type="column" md="6">
                                <UX
                                    id="EmptEndDt"
```

---

## ADA FIX (tooltip) from app/src/Pages/ReactivateAccount/EmploymentDetails/InStateEmploymentDetails/#index.root.jsx
BEFORE:
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptEndDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={ Util.getLabelValue('EmploymentEndDate') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('EmptEndDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptEndDtTooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pb-3">
                            <UX type="column" md="6" className="pl-0">
```
AFTER (ADA compliant):
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptEndDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentEndDate') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('EmptEndDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptEndDtTooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pb-3">
                            <UX type="column" md="6" className="pl-0">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\UXModule\ExperianAutoComplete\ExperianAutoComplete.jsx
```jsx
<UX
                                selector={`#${countryInfoId}`}
                                wraperclassName="countrytooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={`${countryHtmlText} tooltip`}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="countryhelpertextkey"
                            >
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\UXModule\ExperianAutoComplete\ExperianAutoComplete.jsx
```jsx
<UX
                                    selector={`#${countryInfoId}`}
                                    wraperclassName="countrytooltip"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={`${countryHtmlText} tooltip ${Util.getLabelValue('countryhelpertextkey')}`}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="countryhelpertextkey"
                                >
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\CalculateMonetary\#index.root.jsx
```jsx
<UX
                                            linkWith="wbaValueSpan"
                                            position="top"
                                            type="tooltip"
                                            ariaLabel={`${Util.getLabelValue('weeklyBenefitAmount')} ${Util.getLabelValue('tooltip')} ${Util.getLabelValue(AppContext.model.getValue('monetorySummary.basePeriodTypeDescription') === appConstants.DUA ? 'wbatooltipdua' : 'wbatooltip')}`}
                                            tooltipIcon="fa fa-info-circle"
                                            id="wbaheadertip">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\ClaimantHome\#Index.root.jsx
```jsx
<UX
                                    linkWith="selfEmployedInRbtn"
                                    position="top"
                                    ariaLabel={
                                        (Lift.Application.Security.getProfile().claimStatusCD === appConstants.wdrw ||
                                            Lift.Application.Security.getProfile().claimStatusCD === appConstants.expd || 
                                            Lift.Application.Security.getProfile().claimStatusCD === appConstants.inac
                                            ? Util.getLabelValue('fileAClaimLbl') + " " + Util.getLabelValue('actionrequiredtt') + " "
                                            : Util.getLabelValue('claimIsFiledLbl') + " Completed "
                                        ) + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipone')
                                    }
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-self"
                                    labelKey="tooltipone">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\ClaimantHome\#Index.root.jsx
```jsx
<UX
                                    linkWith="selfEmployedIn"
                                    position="top"
                                    ariaLabel={(AppContext.model.getValue('claimantDetail.waiverAct') === 'Y' ||
                                        isEmptyOrUndefined(
                                            AppContext.model.getValue('claimantDetail.worksRegDate'),
                                        )) ?
                                        Util.getLabelValue('registerForWorkLbl') + " completed " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltiptwo') : Util.getLabelValue('registerForWorkLbl') + " " + Util.getLabelValue('actionrequiredtt') + " " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltiptwo')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-self"
                                    labelKey="tooltiptwo">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\ClaimantHome\#Index.root.jsx
```jsx
<UX
                                    linkWith="thirdtooltip"
                                    position="top"
                                    ariaLabel={AppContext.model.getValue('isRequestBenifitsEnabled') ?
                                        Util.getLabelValue('certifyForBenefitsLbl') + " " + Util.getLabelValue('actionrequiredtt') + " " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipthree') : Util.getLabelValue('certifyForBenefitsLbl') + " Completed " + Util.getLabelValue('tooltip') + Util.getLabelValue('tooltipthree')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-third"
                                    labelKey="tooltipthree">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_original_overpayment"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('original_overpayment') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('original_overpayment_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="original_overpayment_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_remaining_overpayment_balance"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('remaining_overpayment_balance') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('remaining_overpayment_balance_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="remaining_overpayment_balance_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_interest"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('interest') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('interest_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="interest_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_penalty"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('penalty') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('penalty_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="penalty_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_fee"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('fee') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('fee_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="fee_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_less_payments"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('less_payments') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('less_payments_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="less_payments_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_less_bankruptcy_pending"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('less_bankruptcy_pending') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('less_bankruptcy_pending_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="less_bankruptcy_pending_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_less_bankruptcy_discharge_affirm"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('less_bankruptcy_discharge_affirm') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('less_bankruptcy_discharge_affirm_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="less_bankruptcy_discharge_affirm_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_refunds_issued"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('refunds_issued') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('refunds_issued_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="refunds_issued_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        linkWith="label_refunds_pending"
                                                        position="top"
                                                        type="tooltip"
                                                        ariaLabel={Util.getLabelValue('refunds_pending') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('refunds_pending_Tooltip')}
                                                        tooltipIcon="fa fa-info-circle"
                                                        labelKey="refunds_pending_Tooltip"
                                                        className="ml-1 d-inline-block small">
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\TransactionSearch\#index.root.jsx
```jsx
<UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    ariaLabel={AppContext.model.getValue('transactionlbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('searchassertivelbl')}
                                    labelKey="searchassertivelbl"
                                />
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\UCXandUCFETransactionSearch\#index.root.jsx
```jsx
<UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="searchassertivelbl"
                                    ariaLabel={Util.getLabelValue('ucxucfetransctionlbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('searchassertivelbl')}
                                />
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\ViewAndMaintain\PaymentSummary\PaymentSummary.jsx
```jsx
<UX
                                selector={`#earn_${deductions[appConstants.zero].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('erngDedct') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="earnDedToolTip"
                            />
```

---

## ADA COMPLIANT PATTERN (tooltip) from app\src\Pages\ViewAndMaintain\PaymentSummary\PaymentSummary.jsx
```jsx
<UX
                                selector={`#othr_${deductions[appConstants.one].$id}`}
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('othrdedctincm') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="otrDedIncmToolTip">
```