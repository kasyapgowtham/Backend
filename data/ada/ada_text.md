# ADA examples for Lift <UX type="text">

---

## ADA FIX (text) from app/src/Pages/MultiClaimantIssueDetails/MultiClaimantAsscEmpClaimants/#index.root.jsx
BEFORE:
```jsx
                                            type="text"
                                            maxValue="120"
                                            maxLength="120"
                                            id="claimantName"
                                            model="multiClaimantAssociatedEmpViewModel.claimantName"
                                            labelKey="claimantnamelbl"
                                            aria-labelledby="claimantName"></UX>
                                    </UX>
                                </UX>

                                <UX type="row">
                                    <UX groupAlign="center" type="buttonGroup" className="button-group-right-aligned button-group-consistent-dimensions">
                                        <UX
```
AFTER (ADA compliant):
```jsx
                                            type="text"
                                            maxValue="120"
                                            maxLength="120"
                                            id="claimantName"
                                            model="multiClaimantAssociatedEmpViewModel.claimantName"
                                            labelKey="claimantnamelbl"
                                            aria-labelledby="claimantName"
                                            autoComplete={Lift.AppConfig.autocompleteValue || 'no-fill'}></UX>
                                    </UX>
                                </UX>

                                <UX type="row">
                                    <UX groupAlign="center" type="buttonGroup" className="button-group-right-aligned button-group-consistent-dimensions">
                                        <UX
```

---

## ADA FIX (text) from app/src/Pages/ManageDept/MakePayment/#Index.root.jsx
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

## ADA FIX (text) from app/src/Pages/PUA/PUAEmploymentDetails/#index.root.jsx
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

## ADA FIX (text) from app/src/Pages/Bam/GenerateCorespondence/Index.jsx
BEFORE:
```jsx
                            sectionType="span"
                            showIf={
                                AppContext.model.getValue('Generatecorres.corresID') ===
                                'BAMEWIPC' ||
                                AppContext.model.getValue('Generatecorres.corresID') === 'BAMEWIDC'
                            }>
                            <p className="sr-only" id="opensamodalid" aria-hidden="true">
                                {Util.getLabelValue('opensamodal')}
                            </p>
                            <UX
                                type="text"
                                maxLength="510"
                                labelKey="emprnamelbl"
                                model="Generatecorres.EmprNM"
                                labelSubstituteText={labelErrors.translate('emprnamelbl')}
```
AFTER (ADA compliant):
```jsx
                            sectionType="span"
                            showIf={
                                AppContext.model.getValue('Generatecorres.corresID') ===
                                'BAMEWIPC' ||
                                AppContext.model.getValue('Generatecorres.corresID') === 'BAMEWIDC'
                            }>
                            <UX
                                type="text"
                                maxLength="510"
                                labelKey="emprnamelbl"
                                model="Generatecorres.EmprNM"
                                labelSubstituteText={labelErrors.translate('emprnamelbl')}
```

---

## ADA FIX (text) from app/src/Pages/DUA/InitialQuestions/#index.root.jsx
BEFORE:
```jsx
                        <UX labelKey="countriesaffect" className="addrequiredasterisk" type="label" />
                        <span aria-live="polite" aria-atomic="true" className="sr-only">{announcement}</span>
                        <UX type="column" className="col-md-12 mb-2">
                            <UX type="para" className="mb-1" labelKey="filterCountyName" />
                            <UX type="row" className="d-flex align-items-center">
                                <UX
                                    type="text"
                                    labelKey="countriesaffect"
                                    ariaLabelText={Util.getLabelValue('countriesaffect') + ' ' + Util.getLabelValue('filterCountyName')}
                                    className="col-md-5 hideCustomLabel mr-3"
                                    placeholder={Util.getLabelValue('typeCountyName')}
                                    model="countyFilterText"
                                    change={(e) => setFilterText(e.target.value)}
                                />
                                <UX
```
AFTER (ADA compliant):
```jsx
                        <UX labelKey="countriesaffect" className="addrequiredasterisk" type="label" />
                        <span aria-live="polite" aria-atomic="true" className="sr-only">{announcement}</span>
                        <UX type="column" className="col-md-12 mb-2">
                            <UX type="para" className="mb-1" labelKey="filterCountyName" />
                            <UX type="row" className="d-flex align-items-center">
                                <UX
                                    id="countyFilterTextId"
                                    type="text"
                                    labelKey="countriesaffect"
                                    className="col-md-5 hideCustomLabel mr-3"
                                    placeholder={Util.getLabelValue('typeCountyName')}
                                    model="countyFilterText"
                                    change={(e) => setFilterText(e.target.value)}
                                />
                                <UX
```

---

## ADA FIX (text) from app/src/Pages/Appeal/AppealCaseFolder/#index.root.jsx
BEFORE:
```jsx
                <UX
                    id={`briefDescription${row.$id}`}
                    model={`AplDocsViewModelList[${row.$id - 1}].docDesc`}
                    type="text"
                    wrap="hard"
                    labelKey="briefDescription"
                    className="hideCustomLabel requireddesc margin-top"
                    labelSubstituteText={labelErrors.translate('briefDescription')}
                    errormessages={{ required: 'common_mandatory_validation', }}
                    wrapperClass="requireddesc"
                    change={() => {
                        onChange(row);
```
AFTER (ADA compliant):
```jsx
                <UX
                    id={`briefDescription${row.$id}`}
                    model={`AplDocsViewModelList[${row.$id - 1}].docDesc`}
                    type="text"
                    wrap="hard"
                    labelKey="briefDescription"
                    ariaLabelText={Util.getLabelValue('briefDescription')}
                    arialabel={Util.getLabelValue('briefDescription')}
                    className="hideCustomLabel requireddesc margin-top"
                    labelSubstituteText={labelErrors.translate('briefDescription')}
                    errormessages={{ required: 'common_mandatory_validation', }}
                    wrapperClass="requireddesc"
                    change={() => {
                        onChange(row);
```

---

## ADA FIX (text) from app/src/Pages/DUA/InitialQuestions/#index.root.jsx
BEFORE:
```jsx
                        <span aria-live="polite" aria-atomic="true" className="sr-only">{announcement}</span>
                        <UX type="column" className="col-md-12 mb-2">
                            <UX type="para" className="mb-1" labelKey="filterCountyName" />
                            <UX type="row" className="d-flex align-items-center">
                                <UX
                                    type="text"
                                    labelKey="filterCountyName"
                                    className="col-md-5 hideCustomLabel mr-3"
                                    placeholder={Util.getLabelValue('typeCountyName')}
                                    model="countyFilterText"
                                    change={(e) => setFilterText(e.target.value)}
                                />
                                <UX
```
AFTER (ADA compliant):
```jsx
                        <span aria-live="polite" aria-atomic="true" className="sr-only">{announcement}</span>
                        <UX type="column" className="col-md-12 mb-2">
                            <UX type="para" className="mb-1" labelKey="filterCountyName" />
                            <UX type="row" className="d-flex align-items-center">
                                <UX
                                    type="text"
                                    labelKey="countriesaffect"
                                    ariaLabelText={Util.getLabelValue('countriesaffect') + ' ' + Util.getLabelValue('filterCountyName')}
                                    className="col-md-5 hideCustomLabel mr-3"
                                    placeholder={Util.getLabelValue('typeCountyName')}
                                    model="countyFilterText"
                                    change={(e) => setFilterText(e.target.value)}
                                />
                                <UX
```

---

## ADA FIX (text) from app/src/Pages/Extensions/EmploymentDetails/OutOfStateEmploymentDetails/#Index.root.jsx
BEFORE:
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
                                <UX
                                    type="text"
```
AFTER (ADA compliant):
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptEndDt"
                                    position="top"
                                    type="tooltip"
                                    labelKey="EmptEndDtTooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentEndDateError') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('EmptEndDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                ></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pb-3">
                            <UX type="column" md="6" className="pl-0">
                                <UX
                                    type="text"
```

---

## ADA FIX (text) from app/src/Pages/RTAA/ContactInformation/#index.root.jsx
BEFORE:
```jsx
                            className="ux-col-md-3 ux-col-xs12 ux-col-sm-12 ux-col-lg-6 ux-col-xl-2 pl-0">
                            <UX
                                labelKey="exhomephonelbl"
                                model="contactInformationViewModel.physAddress.cellExtNU"
                                inputMode="number"
                                type="text"
                                ariaLabelText={Util.getLabelValue('exhomephonelbl')}
                                maxLength="3"></UX>
                        </UX>
                    </UX>

                    <UX type="row" className="d-flex align-content-end">
                        <UX
```
AFTER (ADA compliant):
```jsx
                            className="ux-col-md-3 ux-col-xs12 ux-col-sm-12 ux-col-lg-6 ux-col-xl-2 pl-0">
                            <UX
                                labelKey="exhomephonelbl"
                                model="contactInformationViewModel.physAddress.cellExtNU"
                                inputMode="number"
                                type="text"
                                arialabel={Util.getLabelValue('Extension')}
                                maxLength="3"></UX>
                        </UX>
                    </UX>

                    <UX type="row" className="d-flex align-content-end">
                        <UX
```

---

## ADA FIX (text) from app/src/Pages/InswMaintenance/#index.root.jsx
BEFORE:
```jsx
                                />
                            </UX>
                        </UX>
                        <UX type="row" groupAlign="center">
                            <UX type="column">
                                <UX
                                    defaultOption="true"
                                    id="qtronfile"
                                    labelKey="qtronfilelbl"
                                    list={AppContext.model.getValue('QuarterOnFile')}
                                    model="inswDataModel.qtrOnFile"
                                    optionLabel="display"
                                    optionValue="code"
                                    type="select"
                                    required
                                    labelSubstituteText={LabelErrors.translate('qtronfilelbl')}
                                    errormessages={{ 'required': 'common_mandatory_validation' }}
                                />
                            </UX>
                        </UX>
```
AFTER (ADA compliant):
```jsx
                                />
                            </UX>
                        </UX>
                        <UX type="row" groupAlign="center">
                            <UX type="column">
                                <UX
                                    id="qtronfile"
                                    labelKey="qtronfilelbl"
                                    model="inswDataModel.qtrOnFile"
                                    type="text"
                                    inputMode="number"
                                    min="0"
                                    maxLength="2"
                                    aria-label="qtronfilelbl"
                                    required
                                    labelSubstituteText={LabelErrors.translate('qtronfilelbl')}
                                    errormessages={{ 'required': 'common_mandatory_validation' }}
                                />
                            </UX>
                        </UX>
```

---

## ADA FIX (text) from app/src/Pages/UCXDetailsResponse/#index.root.jsx
BEFORE:
```jsx
        return fcccMessages?.map((_, index) => (
            <UX type="row" key={`fcccrow-${index}`} className="d-flex my-2 align-items-center">
                <UX type="column" className="m-0 p-0 col-6">
                    <UX
                        id={`fcccMessages-${index}`}
                        disabled={AppContext.model.getValue('isDisable')}
                        arialabel={Util.getLabelValue('fcccMessageslbl') + ' ' + `${index}`}
                        model={`ucxDetailsResponseModel.message[${index}]`}
                        type="text"
                        labelKey=""
                        maxLength="840"
                    />
                </UX>

                <UX type="column" className="ux-form-group m-0 p-0 col-6">
                    <UX groupAlign="left" type="buttonGroup">
                        <UX
                            id={`delete-${index}`}
```
AFTER (ADA compliant):
```jsx
        return fcccMessages?.map((_, index) => (
            <UX type="row" key={`fcccrow-${index}`} className="d-flex my-2 align-items-center">
                <UX type="column" className="m-0 p-0 col-6">
                    <UX
                        id={`fcccMessages-${index}`}
                        disabled={AppContext.model.getValue('isDisable')}
                        ariaLabelText={getFcccMessageLabel(index)}
                        model={`ucxDetailsResponseModel.message[${index}]`}
                        type="text"
                        maxLength="840"
                    >{getFcccMessageLabel(index)}</UX>
                </UX>

                <UX type="column" className="ux-form-group m-0 p-0 col-6">
                    <UX groupAlign="left" type="buttonGroup">
                        <UX
                            id={`delete-${index}`}
```

---

## ADA FIX (text) from app/src/Pages/InswMaintenance/#index.root.jsx
BEFORE:
```jsx
                                />
                            </UX>
                        </UX>
                        <UX type="row" groupAlign="center">
                            <UX type="column">
                                <UX
                                    id="qtronfile"
                                    labelKey="qtronfilelbl"
                                    model="inswDataModel.qtrOnFile"
                                    type="text"
                                    inputMode="number"
                                    min="0"
                                    maxLength="2"
                                    aria-label="qtronfilelbl"
                                    required
                                    labelSubstituteText={LabelErrors.translate('qtronfilelbl')}
                                    errormessages={{ 'required': 'common_mandatory_validation' }}
                                />
                            </UX>
                        </UX>
```
AFTER (ADA compliant):
```jsx
                                />
                            </UX>
                        </UX>
                        <UX type="row" groupAlign="center">
                            <UX type="column">
                                <UX
                                    defaultOption="true"
                                    id="qtronfile"
                                    labelKey="qtronfilelbl"
                                    list={AppContext.model.getValue('QuarterOnFile')}
                                    model="inswDataModel.qtrOnFile"
                                    optionLabel="display"
                                    optionValue="code"
                                    type="select"
                                    required
                                    labelSubstituteText={LabelErrors.translate('qtronfilelbl')}
                                    errormessages={{ 'required': 'common_mandatory_validation' }}
                                />
                            </UX>
                        </UX>
```

---

## ADA FIX (text) from app/src/Pages/ManageDept/MakePayment/#Index.root.jsx
BEFORE:
```jsx
                                {formatAmount(AppContext.model.getValue('amountDue'))}
                            </UX>
                            <UX
                                selector="#amountDue"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('amountDue') + ' ' + Util.getLabelValue('tooltip')}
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
                                ariaLabel={ Util.getLabelValue('amountDue') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('amountDueToolTip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="amountDueToolTip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="text"
                                labelKey="pmtAmt"
```

---

## ADA FIX (text) from app/src/Pages/PUA/PUAEmploymentDetails/#index.root.jsx
BEFORE:
```jsx
                                    disabled={isAddressChecked}
                                    labelSubstituteText={labelErrors.translate('incareof')}></UX>
                                <UX
                                    linkWith="incareof"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={ Util.getLabelValue('incareof') + ' ' + Util.getLabelValue('tooltip')}
                                    tooltipIcon="fa fa-info-circle">
                                    <UX type="section" labelKey="InCareOfTooltip"></UX>
                                </UX>
                            </UX>

                            <UX type="column" className="form-field-margin-left">
                                <UX
                                    type="text"
```
AFTER (ADA compliant):
```jsx
                                    disabled={isAddressChecked}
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

---

## ADA FIX (text) from app/src/Pages/ReactivateAccount/EmploymentDetails/OutOfStateEmploymentDetails/#Index.root.jsx
BEFORE:
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptEndDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentEndDate') + ' '
                                        + Util.getLabelValue('tooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptEndDtTooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pb-3 pl-3">
                            <UX type="column" md="6" className="pl-0">
                                <UX
                                    type="text"
```
AFTER (ADA compliant):
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptEndDt"
                                    position="top"
                                    type="tooltip"
                                    labelKey="EmptEndDtTooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentEndDate') + '  ' + Util.getLabelValue('tooltip') + '  ' + Util.getLabelValue('EmptEndDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pb-3 pl-3">
                            <UX type="column" md="6" className="pl-0">
                                <UX
                                    type="text"
```

---

## ADA FIX (text) from app/src/Pages/ManageDept/MakePayment/#Index.root.jsx
BEFORE:
```jsx
                                {formatAmount(AppContext.model.getValue('amountDue'))}
                            </UX>
                            <UX
                                selector="#amountDue"
                                position="top"
                                type="tooltip"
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
                                ariaLabel={ Util.getLabelValue('amountDue') + ' ' + Util.getLabelValue('tooltip')}
                                tooltipIcon="fa fa-info-circle"
                                labelKey="amountDueToolTip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="text"
                                labelKey="pmtAmt"
```

---

## ADA FIX (text) from app/src/Pages/ManageDebt/ElectronicPaymentAuthorization/#Index.root.jsx
BEFORE:
```jsx
                            <UX type="row" className="form-row-container">
                                <UX type="column" className="form-field-single-column">
                                    <UX
                                        selector="#bank_accountnumber"
                                        position="top"
                                        type="tooltip"
                                        tooltipIcon="fa fa-info-circle"
                                        labelKey="bank_accountnumber_Tooltip"></UX>

                                    <UX
                                        type="text"
                                        labelKey="bank_accountnumber"
```
AFTER (ADA compliant):
```jsx
                            <UX type="row" className="form-row-container">
                                <UX type="column" className="form-field-single-column">
                                    <UX
                                        selector="#bank_accountnumber"
                                        position="top"
                                        type="tooltip"
                                        ariaLabel={Util.getLabelValue('bank_accountnumber') + ' '
                                            + Util.getLabelValue('tooltip')}
                                        tooltipIcon="fa fa-info-circle"
                                        labelKey="bank_accountnumber_Tooltip"></UX>

                                    <UX
                                        type="text"
                                        labelKey="bank_accountnumber"
```

---

## ADA FIX (text) from app/src/Pages/Bam/QCAuditLog/Index.jsx
BEFORE:
```jsx
                );
            } else {
                return (
                    <UX
                        type="text"
                        required
                        className="hideCustomLabel requireddesc"
                        labelSubstituteText={labelErrors.translate('recipienterrorlbl')}
                        errormessages={{
                            required: 'common_mandatory_validation',
                        }}
                        disabled={
                            AppContext.model.getValue('AuditWorkItemViewModel[0].StatusCd') ===
                            'Completed'
                        }
                        id={`EditGrossWages${index} `}

```
AFTER (ADA compliant):
```jsx
                );
            } else {
                return (
                    <UX
                        type="text"
                        required
                        className="w-100 hideCustomLabel requireddesc"
                        labelSubstituteText={labelErrors.translate('recipienterrorlbl')}
                        labelKey="recipienterrorlbl"
                        errormessages={{
                            required: 'common_mandatory_validation',
                        }}
                        ariaLabelText={Util.getLabelValue('recipienterrorlbl')}
                        disabled={
                            AppContext.model.getValue('AuditWorkItemViewModel[0].StatusCd') ===
                            'Completed'
                        }
                        id={`EditGrossWages${index} `}

```

---

## ADA FIX (text) from app/src/Pages/Benefits/Claims/Bam/GenerateCorespondence/Index.jsx
BEFORE:
```jsx
                            sectionType="span"
                            showIf={
                                AppContext.model.getValue('Generatecorres.corresID') ===
                                'BAMEWIPC' ||
                                AppContext.model.getValue('Generatecorres.corresID') === 'BAMEWIDC'
                            }>
                            <UX
                                type="text"
                                maxLength="15"
                                labelKey="emprnamelbl"
                                model="Generatecorres.EmprNM"
                                labelSubstituteText={labelErrors.translate('emprnamelbl')}
```
AFTER (ADA compliant):
```jsx
                            sectionType="span"
                            showIf={
                                AppContext.model.getValue('Generatecorres.corresID') ===
                                'BAMEWIPC' ||
                                AppContext.model.getValue('Generatecorres.corresID') === 'BAMEWIDC'
                            }>
                            <p className="sr-only" id="opensamodalid" aria-hidden="true">
                                {Util.getLabelValue('opensamodal')}
                            </p>
                            <UX
                                type="text"
                                maxLength="15"
                                labelKey="emprnamelbl"
                                model="Generatecorres.EmprNM"
                                labelSubstituteText={labelErrors.translate('emprnamelbl')}
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                type="text"
                                                model={`financialwaiver.dependents.${index}.name`}
                                                ariaLabel={Util.getLabelValue('dependentname')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                type="text"
                                                model={`financialwaiver.dependents.${index}.ssn`}
                                                inputMode="numeric"
                                                maxLength="9"
                                                ariaLabel={Util.getLabelValue('dependentsocialsecuritynumber')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                type="text"
                                                model={`financialwaiver.dependents.${index}.relationship`}
                                                ariaLabel={Util.getLabelValue('relationshiptoyou')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                type="text"
                                                model={`financialwaiver.dependents.${index}.address`}
                                                ariaLabel={Util.getLabelValue('dependentaddress')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                type="text"
                                                model={`financialwaiver.dependents.${index}.age`}
                                                maxLength="3"
                                                inputMode="numeric"
                                                ariaLabel={Util.getLabelValue('dependentage')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                    type="text"
                                                    model={`financialwaiver.income.${index}.year`}
                                                    maxLength="4"
                                                    inputMode="numeric"
                                                    ariaLabel={Util.getLabelValue('year')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                    type="text"
                                                    inputMode="decimal"
                                                    model={`financialwaiver.income.${index}.claimantamount`}
                                                    ariaLabel={Util.getLabelValue('youramount')}
                                                    change={(e) => {
                                                        updateIncomeAmount(
                                                            index,
                                                            'claimantamount',
                                                            e.target.value,
                                                        );
                                                    }}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                type="text"
                                                model={`financialwaiver.income.${index}.claimantsource`}
                                                ariaLabel={Util.getLabelValue('yoursource')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                    type="text"
                                                    inputMode="decimal"
                                                    model={`financialwaiver.income.${index}.dependentamount`}
                                                    ariaLabel={Util.getLabelValue('dependentamount')}
                                                    change={(e) => {
                                                        updateIncomeAmount(
                                                            index,
                                                            'dependentamount',
                                                            e.target.value,
                                                        );
                                                    }}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                type="text"
                                                model={`financialwaiver.income.${index}.dependentsource`}
                                                ariaLabel={Util.getLabelValue('dependentsource')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\HCTC\#index.root.jsx
```jsx
<UX
                                id="dob"
                                model="hctcparticipant.dob"
                                type="text"
                                autoComplete={Lift.AppConfig.autocompleteValue || 'off'}
                                labelKey="doblbl"
                                required
                                aria-describedby="dob-error"
                                maxLength="8"
                                labelSubstituteText={LabelErrors.translate('doblbl')}
                                validationRules="YYYYMMDDDateValidator"
                                errormessages={{
                                    required: 'common_mandatory_validation',
                                    YYYYMMDDDateValidator: 'invalid_date',
                                }}
                            />
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\HCTC\#index.root.jsx
```jsx
<UX
                                id="eligdate"
                                model="hctcparticipant.eligdate"
                                type="text"
                                labelKey="eligdate"
                                required
                                aria-describedby={`eligdate-error ${labelErrors.$id}`}
                                labelSubstituteText={LabelErrors.translate('eligdate')}
                                validationRules="YYYYMMDateValidator"
                                errormessages={{
                                    required: 'common_mandatory_validation',
                                    YYYYMMDateValidator: 'invalid_date',
                                }}
                            />
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\MainProgramSearch\#index.root.jsx
```jsx
<UX
                                    id="programNameTxt"
                                    readOnly={false}
                                    model="duaProgramViewModel.prgmName"
                                    type="text"
                                    className="dtmb-form-input"
                                    ariaLabel="Program Name"
                                    maxLength="60"
                                    labelKey="programnametxt">
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\SubmitTaxIntercept\#index.root.jsx
```jsx
<UX
                                    type="text"
                                    inputMode="decimal"
                                    ariaLabel="check_TRD"
                                    decimals={2}
                                    labelKey="check_TRD"
                                    required="true"
                                    prefixLabelText="$"
                                    fixedDecimalScale={2}
                                    maxLength="14"
                                    model="totChkAm"
                                    errormessages={{ required: 'common_mandatory_validation', }}
                                    labelSubstituteText={labelErrors.translate('check_TRD')}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\UCXDetailsResponse\#index.root.jsx
```jsx
<UX
                        id={`fcccMessages-${index}`}
                        disabled={AppContext.model.getValue('isDisable')}
                        ariaLabelText={getFcccMessageLabel(index)}
                        model={`ucxDetailsResponseModel.message[${index}]`}
                        type="text"
                        maxLength="840"
                    >
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\WorksharePlanSearch\#index.root.jsx
```jsx
<UX
                                id='planidnumber'
                                type="text"
                                readOnly={false}
                                aria-describedby="planid-desc"
                                inputMode="numeric"
                                maxLength="9"
                                labelSubstituteText={labelErrors.translate('PlanId')}
                                errormessages={{ required: 'common_mandatory_validation' }}
                                model="WorksharePlanSearchModel.PlanId"
                                labelKey="PlanIdlbl"
                                placeholder=""
                            />
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\ViewAndMaintain\TRA\AddBreakDetails\#index.root.jsx
```jsx
<UX
                                    type="text"
                                    aria-describedby="actlstrtdt-error"
                                    labelKey="actlstrtdt"
                                    validationRules={'AllowNumericOnly'}
                                    errormessages={{
                                        DateDifferenceValidator: 'strtdterrmsg',
                                        AllowNumericOnly: 'numericonly',
                                    }}
                                    maxLength="4"
                                    model="breakDetailsViewModel.actualBreakDay">
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                        className="pr-4"
                                        type="text"
                                        id="lblSchoolName"
                                        aria-labelledby="TaaAprvd lblSchoolName"
                                        labelKey="lblSchoolName"
                                        ariaLabelText={Util.getLabelValue('lblSchoolName')}
                                        maxLength="30"
                                        model="waiverDetailsViewModel.schoolName">
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\RTAA\AddReEmployment\#index.root.jsx
```jsx
<UX
                            type="text"
                            labelKey="reEmprName"
                            disabled={
                                AppContext.model.getValue('claimantRTAAflag') &&
                                Lift.Application.Security.getProfile().userTP ===
                                Lift.Application.AppConstants.claimant
                            }
                            required
                            aria-required="true"
                            maxLength="40"
                            model="rTAAEmploymentDetailViewModel.reEmprName"
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}
                            labelSubstituteText={labelErrors.translate('reEmprName')}
                            autoComplete={Lift.AppConfig.autocompleteValue || 'off'}>
```

---

## ADA COMPLIANT PATTERN (text) from app\src\Pages\RTAA\AddReEmployment\#index.root.jsx
```jsx
<UX
                            type="text"
                            labelKey="reEmprAddr"
                            disabled={
                                AppContext.model.getValue('claimantRTAAflag') &&
                                Lift.Application.Security.getProfile().userTP ===
                                Lift.Application.AppConstants.claimant
                            }
                            required
                            aria-required="true"
                            maxLength="100"
                            model="rTAAEmploymentDetailViewModel.reEmprAddr"
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}
                            labelSubstituteText={labelErrors.translate('reEmprAddr')}>
```