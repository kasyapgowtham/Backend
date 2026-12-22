# ADA examples for Lift <UX type="select">

---

## ADA FIX (select) from app/src/Pages/ViewAndMaintain/ChildSupportSummary/#index.root.jsx
BEFORE:
```jsx
                            <UX type="header" labelKey="addchildsupportheader" header-size="2"></UX>
                        </UX>
                        <UX type="lineBreak"></UX>
                    </UX>

                    <UX type="row" className="row col-sm-12">
                        <UX type="column" className="col-sm-5 pl-3 flexinline">
                            <UX type="para" labelKey="selectstateorterritorytext"></UX>
                            <span className="required-asterisk" aria-hidden="true"></span>
                        </UX>
                        <UX type="column" className="col-sm-7 pl-3 text-right">
                            <UX
                                type="select"
                                model="childSupportViewModel.selectedState_CD"
                                ref-table="STATE_PRVNC"
```
AFTER (ADA compliant):
```jsx
                            <UX type="header" labelKey="addchildsupportheader" header-size="2"></UX>
                        </UX>
                        <UX type="lineBreak"></UX>
                    </UX>

                    <UX type="row" className="row col-sm-12">
                        <UX type="column" className="col-sm-5 pl-3">
                            <UX type="para" labelKey="selectstateorterritorytext" className="required-asterisk"></UX>
                        </UX>
                        <UX type="column" className="col-sm-7 pl-3 text-right">
                            <UX
                                type="select"
                                model="childSupportViewModel.selectedState_CD"
                                ref-table="STATE_PRVNC"
```

---

## ADA FIX (select) from app/src/Pages/ReactivateAccount/EmploymentDetails/InStateEmploymentDetails/#index.root.jsx
BEFORE:
```jsx
                                    labelSubstituteText={labelErrors.translate('rateofpay')}></UX>
                                <UX
                                    linkWith="rateofpay"
                                    position="top"
                                    type="tooltip"
                                    labelKey="RateOFPayTooltip"
                                    ariaLabel={ Util.getLabelValue('rateofpay') + ' ' + Util.getLabelValue('tooltip')+ ' ' + stripHtmlTags(Util.getLabelValue('RateOFPayTooltip'))}
                                    tooltipIcon="fa fa-info-circle">
                                </UX>
                            </UX>
                            <UX type="column" md="6">
                                <UX
                                    type="select"
```
AFTER (ADA compliant):
```jsx
                                    labelSubstituteText={labelErrors.translate('rateofpay')}></UX>
                                <UX
                                    linkWith="rateofpay"
                                    position="top"
                                    type="tooltip"
                                    labelKey="RateOFPayTooltip"
                                    ariaLabel={Util.getLabelValue('rateofpay') + ' ' + Util.getLabelValue('tooltip') + ' ' + stripHtmlTags(Util.getLabelValue('RateOFPayTooltip'))}
                                    tooltipIcon="fa fa-info-circle">
                                </UX>
                            </UX>
                            <UX type="column" md="6">
                                <UX
                                    type="select"
```

---

## ADA FIX (select) from app/src/Pages/InswMaintenance/#index.root.jsx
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

## ADA FIX (select) from app/src/Pages/RTAA/ContactInformation/#index.root.jsx
BEFORE:
```jsx
                            tooltipIcon="fa fa-info-circle"
                            labelKey="PreferredLanguageHelpText"></UX>
                    </UX>
                    <UX type="row" className="d-flex align-items-end">
                        <UX type="column" className="pr-0 col-12 pl-0" md="6">
                            <UX
                                defaultOption="true"
                                list="ADDITIONAL_PREFERRED_LANGUAGES"
                                model="contactInformationViewModel.prefLanguage1Cd"
                                type="select"
                                defaultOptionLabelKey="pickanoption"
                                placeholder={Util.getLabelValue('select')}
                                labelKey={Util.getLabelValue('langpref') + " " + Util.getLabelValue('PreferredLanguage')}
                                optionLabel="description"
                                optionValue="code"
                                className="pb-3 pt-0 hideCustomLabel"
                                required={
                                    AppContext.model.getValue(
                                        'contactInformationViewModel.prefLanguage1Cd',
```
AFTER (ADA compliant):
```jsx
                            tooltipIcon="fa fa-info-circle"
                            labelKey="PreferredLanguageHelpText"></UX>
                    </UX>
                    <UX type="row" className="d-flex align-items-end">
                        <UX type="column" className="pr-0 col-12 pl-0" md="6">
                            <UX

                                defaultOption="true"
                                list="ADDITIONAL_PREFERRED_LANGUAGES"
                                model="contactInformationViewModel.prefLanguage1Cd"
                                type="select"
                                defaultOptionLabelKey="pickanoption"
                                placeholder={Util.getLabelValue('select')}
                                ariaLabelText={Util.getLabelValue('langpref') + " " + Util.getLabelValue('PreferredLanguage')}
                                optionLabel="description"
                                optionValue="code"
                                className="pb-3 pt-0 hideCustomLabel"
                                required={
                                    AppContext.model.getValue(
                                        'contactInformationViewModel.prefLanguage1Cd',
```

---

## ADA FIX (select) from app/src/Pages/InswMaintenance/#index.root.jsx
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

## ADA FIX (select) from app/src/Pages/Correspondence/ManageCorrespondence/#index.root.jsx
BEFORE:
```jsx
                                        labelKey="search"></UX>
                                </UX>
                                <UX type="row" className="col-xl-4 col-md-4 col-sm-4">

                                    <UX
                                        type="select"
                                        readOnly={false}
                                        model="Corrsearch.searchCriteria"
                                        ref-table="CORRES_FILTER"
                                        defaultOption="true"
                                        labelKey="filterSearchlbl"
                                        defaultOptionLabelKey="pickanoptlbl"
                                    ></UX>
                                </UX>
                            </UX>
                            <UX type="lineBreak"></UX>
                            <UX type="row" className="checkBoxTextAlign">
                                <UX
                                    id="checkbox"
```
AFTER (ADA compliant):
```jsx
                                        labelKey="search"></UX>
                                </UX>
                                <UX type="row" className="col-xl-4 col-md-4 col-sm-4">

                                    <UX
                                        type="select"
                                        id="filterSearch"
                                        readOnly={false}
                                        model="Corrsearch.searchCriteria"
                                        ref-table="CORRES_FILTER"
                                        defaultOption="true"
                                        labelKey="filterSearchlbl"
                                        aria-label={Util.getLabelValue('pickanoptionbl')}
                                        defaultOptionLabelKey="pickanoptlbl"></UX>

                                </UX>
                            </UX>
                            <UX type="lineBreak"></UX>
                            <UX type="row" className="checkBoxTextAlign">
                                <UX
                                    id="checkbox"
```

---

## ADA FIX (select) from app/src/Pages/ReactivateAccount/EmploymentDetails/InStateEmploymentDetails/#index.root.jsx
BEFORE:
```jsx
                                    required
                                    labelSubstituteText={labelErrors.translate('rateofpay')}></UX>
                                <UX
                                    linkWith="rateofpay"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={ Util.getLabelValue('rateofpay') + ' ' + Util.getLabelValue('tooltip')}
                                    tooltipIcon="fa fa-info-circle">
                                    <UX type="section" labelKey="RateOFPayTooltip"></UX>
                                </UX>
                            </UX>
                            <UX type="column" md="6">
                                <UX
                                    type="select"
                                    required
```
AFTER (ADA compliant):
```jsx
                                    required
                                    labelSubstituteText={labelErrors.translate('rateofpay')}></UX>
                                <UX
                                    linkWith="rateofpay"
                                    position="top"
                                    type="tooltip"
                                    labelKey="RateOFPayTooltip"
                                    ariaLabel={ Util.getLabelValue('rateofpay') + ' ' + Util.getLabelValue('tooltip')+ ' ' + stripHtmlTags(Util.getLabelValue('RateOFPayTooltip'))}
                                    tooltipIcon="fa fa-info-circle">
                                </UX>
                            </UX>
                            <UX type="column" md="6">
                                <UX
                                    type="select"
                                    required
```

---

## ADA FIX (select) from app/src/UXModule/ExperianAutoComplete/ExperianAutoComplete.jsx
BEFORE:
```jsx
                                </UX>
                            </UX>
                        )}
                    <UX
                        type="select"
                        aria-labelledby={`countryLabel_${props.appContextName.replace(/\./g, '_')}`}
                        ariaLabelText={countryHtmlText}
                        defaultOptionLabelKey="pickanoptlbl"
                        optionLabel="description"
                        labelKey="countryhelpertextkey"
                        className="hideCustomLabel mt-0"
                        optionValue="code"
                        list="filteredcountryList"
                        model={props.appContextName + '.countryCD'}
                        disabled={props.disabled}
                        change={(e) => {
```
AFTER (ADA compliant):
```jsx
                                </UX>
                            </UX>
                        )}
                    <UX
                        type="select"
                        aria-labelledby={`countryLabel_${props.appContextName.replace(/\./g, '_')}`}
                        defaultOptionLabelKey="pickanoptlbl"
                        optionLabel="description"
                        labelKey="country"
                        className="hideCustomLabel mt-0"
                        optionValue="code"
                        list="filteredcountryList"
                        model={props.appContextName + '.countryCD'}
                        disabled={props.disabled}
                        change={(e) => {
```

---

## ADA FIX (select) from app/src/Pages/Benefits/NonMonetary/Appeal/ScheduleStaffHearing/#index.root.jsx
BEFORE:
```jsx
                                    <UX
                                        id={`time${index}`}
                                        defaultOption="true"
                                        ref-table="HEARING_STAFF"
                                        model={`scheduleStaffHearingData.staffList[${index}]`}
                                        type="select"
                                        labelKey="staff"
                                        ariaLabelText={staffLabel}
                                        required={index === 0}
                                        labelSubstituteText={labelErrors.translate('staff')}
                                        errormessages={{ required: 'common_mandatory_validation', }}
                                    ></UX>
                                </UX>

```
AFTER (ADA compliant):
```jsx
                                    <UX
                                        id={`time${index}`}
                                        defaultOption="true"
                                        ref-table="HEARING_STAFF"
                                        model={`scheduleStaffHearingData.staffList[${index}]`}
                                        type="select"
                                        labelText={Util.getLabelValue("staff") + ' ' + staffNumber}
                                        required={index === 0}
                                        labelSubstituteText={labelErrors.translate('staff')}
                                        errormessages={{ required: 'common_mandatory_validation', }}
                                    ></UX>
                                </UX>

```

---

## ADA FIX (select) from app/src/Pages/Benefits/Workshare/ModifyWorksharePlan/#index.root.jsx
BEFORE:
```jsx
                                    ? 'reqrsnforwithtermlbl'
                                    : 'rsnforwithtermlbl'
                            }
                            className="col-12 col-sm-6 text-right bold-text"></UX>
                        <UX
                            type="select"
                            className="hideRequiredLabel ux-col-md-6 m-0 pl-0"
                            model="wrkshrupdate.rsnforwithterm"
                            list="lookupForRsnCD"
                            optionValue="code"
                            optionLabel="display"
                            ariaLabelText="datafield"
                            required={
                                AppContext.model.getValue('wrkshrupdate.terminate') ===
                                appConstants.yes ||
                                AppContext.model.getValue('wrkshrupdate.withdraw') === appConstants.yes
                            }
                            disabled={
```
AFTER (ADA compliant):
```jsx
                                    ? 'reqrsnforwithtermlbl'
                                    : 'rsnforwithtermlbl'
                            }
                            className="col-12 col-sm-6 text-right bold-text"></UX>
                        <UX
                            type="select"
                            className="hideRequiredLabel ux-col-md-6 m-0 pl-0 hideCustomLabel"
                            model="wrkshrupdate.rsnforwithterm"
                            list="lookupForRsnCD"
                            optionValue="code"
                            optionLabel="display"
                            ariaLabelText={Util.getLabelValue('rsnforwithtermlbl')}
                            required={
                                AppContext.model.getValue('wrkshrupdate.terminate') ===
                                appConstants.yes ||
                                AppContext.model.getValue('wrkshrupdate.withdraw') === appConstants.yes
                            }
                            disabled={
```

---

## ADA FIX (select) from app/src/Pages/Benefits/NonMonetary/EligiblityMonetaryIssues/IssueDetails/IssueFactFindingSummary/IssueFactFindingSummary.jsx
BEFORE:
```jsx
                    <UX
                        id={`actionsreceived${row.$id}`}
                        defaultOption="true"
                        ref-table="FACT_RECEIVED_ACTION"
                        model={`actnRecicieved[${row.$id}].action`}
                        type="select"
                        ariaLabelText={Util.getLabelValue('action')}
                        className="w-100"
                        optionLabel="description"
                        optionValue="code"
                        change={() => {
                            AppContext.model.setValue('ffid', row.ffid);
                            AppContext.model.setValue('actnRecicieved.rowid', row.$id);
                            AppContext.model.setValue('entityStoreRecordId', row.entityStoreRecordId);
```
AFTER (ADA compliant):
```jsx
                    <UX
                        id={`actionsreceived${row.$id}`}
                        defaultOption="true"
                        ref-table="FACT_RECEIVED_ACTION"
                        model={`actnRecicieved[${row.$id}].action`}
                        type="select"
                        labelKey="action"
                        className="w-100 hideCustomLabel"
                        optionLabel="description"
                        optionValue="code"
                        change={() => {
                            AppContext.model.setValue('ffid', row.ffid);
                            AppContext.model.setValue('actnRecicieved.rowid', row.$id);
                            AppContext.model.setValue('entityStoreRecordId', row.entityStoreRecordId);
```

---

## ADA FIX (select) from app/src/Pages/Benefits/Claims/Bam/QCAuditLog/Index.jsx
BEFORE:
```jsx
        if (row.recordCreated || row.recordModified) {
            return (
                <UX
                    type="select"
                    list="recipentcodelist"
                    required
                    className="hideCustomLabel"
                    placeholder="Pick an option"
                    optionLabel="display"
                    disabled={
                        AppContext.model.getValue('AuditWorkItemViewModel[0].StatusCd') ===
                        'Completed'
                    }
                    optionValue="code"
                    id={`EditGrossWagesreceipient${index}`}
                    ariaLabelText={`${profile.firstNA} ${profile.lastNA}`}
                    model={`AuditLogItemViewModel[${row.$id - 1}].claimantOrEmployer`}
                    errormessages={{ required: 'common_mandatory_validation', }}
                    change={(e) => {
                        updateClaimentName(e, row);
                    }}></UX>
            );
        } else {
            const recipentName = AppContext.model
```
AFTER (ADA compliant):
```jsx
        if (row.recordCreated || row.recordModified) {
            return (
                <UX
                    type="select"
                    list="recipentcodelist"
                    required
                    labelKey="claimantemployerlbl"
                    className="hideCustomLabel requireddesc"
                    placeholder="Pick an option"
                    optionLabel="display"
                    disabled={
                        AppContext.model.getValue('AuditWorkItemViewModel[0].StatusCd') ===
                        'Completed'
                    }
                    optionValue="code"
                    id={`EditGrossWagesreceipient${index}`}

                    model={`AuditLogItemViewModel[${row.$id - 1}].claimantOrEmployer`}
                    errormessages={{ required: 'common_mandatory_validation', }}
                    labelSubstituteText={labelErrors.translate('claimantemployerlbl')}
                    change={(e) => {
                        updateClaimentName(e, row);
                    }}></UX>
            );
        } else {
            const recipentName = AppContext.model
```

---

## ADA FIX (select) from app/src/Pages/Benefits/Claims/ViewAndMaintain/TRA/AddExtenuatingDetails/#index.root.jsx
BEFORE:
```jsx
                            labelKey="lblextensiondate"
                            aria-describedby="extensiondate-error"
                            labelSubstituteText={labelErrors.translate('extensiondate')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}>
                            <span id ="extensiondate-error" hidden aria-live="assertive">{Util.getLabelValue('ariaInvalidDate')}</span>
                           </UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            type="select"
                            defaultOption="true"
                            id="drpdownStatus"
```
AFTER (ADA compliant):
```jsx
                            labelKey="lblextensiondate"
                            aria-describedby="extensiondate-error"
                            labelSubstituteText={labelErrors.translate('extensiondate')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}>
                            <span id="extensiondate-error" hidden aria-live="assertive">{Util.getLabelValue('ariaInvalidDate')}</span>
                        </UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            type="select"
                            defaultOption="true"
                            id="drpdownStatus"
```

---

## ADA FIX (select) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary cursor-pointer"
                type="icon"
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };

    const Service = (index, row) => {
        return (
            <UX
                ref-table="SERVICE_TYPES"
                defaultOption="true"
                ariaLabelText = {Util.getLabelValue('service')}
                model={`serviceDetailsSearch[${row.$id}].serviceType`}
                type="select"></UX>
        );
    };

    const Datee = (index, row) => {
        return (
            <UX
                type="date"
                maskedLabelKey = {Util.getLabelValue('datee')}
                model={`serviceDetailsSearch[${row.$id}].seriveDate`}></UX>
        );
    };
    const Delete = (index, row) => {
        return (
            <UX type="section">
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary cursor-pointer"
                type="icon"
                tabIndex="0"
                ariaLabel={Util.getLabelValue('DeleteNoteAria') + ' ' + row.createUser}
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };

    const Service = (index, row) => {
        return (
            <UX
                id={`serviceDetailsSearchService${row.$id}`}
                ref-table="SERVICE_TYPES"
                defaultOption="true"
                labelKey="service"
                className="hideCustomLabel"
                model={`serviceDetailsSearch[${row.$id}].serviceType`}
                type="select"></UX>
        );
    };

    const Datee = (index, row) => {
        return (
            <UX
                id={`serviceDetailsSearchDate${row.$id}`}
                type="date"
                labelKey="datee"
                className="hideCustomLabel"
                model={`serviceDetailsSearch[${row.$id}].seriveDate`}></UX>
        );
    };
    const Delete = (index, row) => {
        return (
            <UX type="section">
```

---

## ADA FIX (select) from app/src/Pages/Benefits/WorkFlow/Monetary/MonetaryPermission/#index.root.jsx
BEFORE:
```jsx
        }

        AppContext.model.setValue('modifiedList', modifiedList);
    };

    const accessCode = (_colData, rowData, index) => {
        return (
            <UX
                id={`Access${rowData.$id}`}
                ref-table="YESNO"
                type="select"
                labelKey="accesslbl"
                ariaLabelText="defaultselect"
                className="mobile-select hideCustomLabel"
                model={`allWorkItems[${index}].access`}
                change={(e) => {
                    setModifiedAccess(e.target.value, index);
                }}
            />
```
AFTER (ADA compliant):
```jsx
        }

        AppContext.model.setValue('modifiedList', modifiedList);
    };

    const accessCode = (_colData, rowData, index) => {
        const queueName = rowData?.queueName ? String(rowData.queueName).trim() : '';
        const accessLabel = Util.getLabelValue('accesslbl') || '';
        const ariaLabel = `${queueName} ${accessLabel}`.replace(/\s+/g, ' ').trim();

        return (
            <UX
                id={`Access${rowData.$id}`}
                ref-table="YESNO"
                type="select"
                labelKey="accesslbl"
                ariaLabelText={ariaLabel}
                className="mobile-select hideCustomLabel"
                model={`allWorkItems[${index}].access`}
                change={(e) => {
                    setModifiedAccess(e.target.value, index);
                }}
            />
```

---

## ADA FIX (select) from app/src/Pages/Revenue/Workflow/ProcessLevyWorkflow/#Index.root.jsx
BEFORE:
```jsx
                                    AppContext.model.getValue('LevyData.WkflStatusCd',) !== appConstants.workflowstatus.closed &&
                                    AppContext.model.getValue('LevyData.WkflStatusCd',) !== appConstants.Closed &&
                                    AppContext.model.getValue('isManualLevy')
                                }
                                className="px-0">
                                <UX type="para">
                                    <UX type="section" labelKey="reasonlbl" sectionType="span" className="kv-value sr-only">,</UX>
                                    {appConstants.notavailble}</UX>
                            </UX>
                        </UX>
                    </UX>
                </UX>
                <UX type="row" className="col-12 px-0"
                    showIf={
```
AFTER (ADA compliant):
```jsx
                                    AppContext.model.getValue('LevyData.WkflStatusCd',) !== appConstants.workflowstatus.closed &&
                                    AppContext.model.getValue('LevyData.WkflStatusCd',) !== appConstants.Closed &&
                                    AppContext.model.getValue('isManualLevy')
                                }
                                className="px-0">
                                <UX type="para">
                                    <UX
                                        defaultOption="true"
                                        model="ProcessLevyWorkflowRequstDetails.Reason"
                                        optionLabel="description"
                                        optionValue="code" id="reasonlevyselect"
                                        type="select"
                                        disabled={secureComp}

                                        ariaLabelText="Reason"
                                        className="hide-errorlabel"
                                        list="wkflItemFetchlevyReleaseReasonList">
                                    </UX>
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                </UX>
                <UX type="row" className="col-12 px-0"
                    showIf={
```

---

## ADA COMPLIANT PATTERN (select) from app\src\UXModule\AddressEntryModal\AddressEntryModal.jsx
```jsx
<UX
                        defaultOption="true"
                        model={props.appContextName + '.countryCD'}
                        type="select"
                        labelKey="country"
                        placeholder={Util.getLabelValue('placeholderCountry')}
                        optionLabel="description"
                        optionValue="code"
                        list="COUNTRY_NAME"
                        disabled={isEditable || isCountryReadonly || isStateCountryReadonly}
                        showIf={props.required}
                        required={props.required}
                        labelSubstituteText={LabelErrors.translate('country')}
                        errormessages={{ required: 'common_mandatory_validation' }}
                        change={(e) => {
                            onCountryChange(e);
                        }}
                        helperTextLabelKey="mustcontact"
                        ariaLabelText="Country drop down">
```

---

## ADA COMPLIANT PATTERN (select) from app\src\UXModule\ExperianAutoComplete\ExperianAutoComplete.jsx
```jsx
<UX
                        type="select"
                        aria-labelledby={`countryLabel_${props.appContextName.replace(/\./g, '_')}`}
                        defaultOptionLabelKey="pickanoptlbl"
                        optionLabel="description"
                        labelKey="country"
                        className="hideCustomLabel mt-0"
                        optionValue="code"
                        list="filteredcountryList"
                        model={props.appContextName + '.countryCD'}
                        disabled={props.disabled}
                        change={(e) => {
                            onCountryChange(e);
                        }}
                        readOnly={false}
                        id={`countrydrop_${props.appContextName.replace(/\./g, '_')}`}>
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\ExtensionProgram\ExtensionProgram.jsx
```jsx
<UX
                                    type="select"
                                    ariaLabelText="select SP_Prior Extension Program Name "
                                    defaultOption="true"
                                    disabled={
                                        isValueNullOrEmptyOrUndefined(AppContext.model.getValue('programExt.priorExtExhstEligDT')) || AppContext.model.getValue('EditFlag')
                                    }
                                    required={!isValueNullOrEmptyOrUndefined(AppContext.model.getValue('programExt.priorExtExhstEligDT'))}
                                    optionLabel="prgmNA"
                                    optionValue="programID"
                                    list="extPrgrm"
                                    defaultOptionLabelKey="pickanoption"
                                    model="programExt.priorExtPrgmID"
                                    labelKey="priorextprgmna"
                                    labelSubstituteText={LabelErrors.translate('priorextprgmna')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}>
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\FinancialWaiver\#Index.root.jsx
```jsx
<UX
                                                    type="select"
                                                    model={`financialwaiver.income.${index}.month`}
                                                    list={monthOptions}
                                                    optionLabel="description"
                                                    optionValue="code"
                                                    ariaLabel={Util.getLabelValue('month')}>
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\IB6Discrepancies\#index.root.jsx
```jsx
<UX
                                            id="year"
                                            type="select"
                                            list={lastFiveYears}
                                            optionLabel="display"
                                            optionValue="code"
                                            model="ib6DiscrepancySearchModel.year"
                                            labelKey="yearlbl"
                                            readOnly={false}
                                            aria-labelledby="year"
                                        />
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\IB6Discrepancies\#index.root.jsx
```jsx
<UX
                                            id="quarter"
                                            type="select"
                                            defaultOptionLabelKey="alllbl"
                                            defaultOption="true"
                                            ref-table="QUARTER_OPTIONS"
                                            model="ib6DiscrepancySearchModel.qtr"
                                            optionLabel="display"
                                            optionValue="code"
                                            labelKey="quarterlbl"
                                            ariaLabelText="quarter"
                                            readOnly={false}
                                        />
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\IB6Discrepancies\#index.root.jsx
```jsx
<UX
                                            id="state"
                                            defaultOption="true"
                                            ref-table="STATE_PRVNC"
                                            model="ib6DiscrepancySearchModel.state"
                                            optionLabel="display"
                                            optionValue="code"
                                            type="select"
                                            labelKey="statelbl"
                                            ariaLabelText="state"
                                            readOnly={false}
                                            required
                                            labelSubstituteText={LabelErrors.translate('statelbl')}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}
                                        />
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\IB6OutgoingSummary\#index.root.jsx
```jsx
<UX
                                            id="year"
                                            defaultOptionLabelKey="selectonelbl"
                                            list={getYears(
                                                Lift.Application.AppConstants.numberFive,
                                            )}
                                            model="ib6SearchModel.year"
                                            optionLabel="display"
                                            optionValue="code"
                                            defaultOption="true"
                                            type="select"
                                            labelKey="yearlbl"
                                            readOnly={false}
                                            aria-label="yearSelectFromDropdownAriaLabel"
                                            required
                                            labelSubstituteText={LabelErrors.translate('yearlbl')}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}
                                        />
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\IB6OutgoingSummary\#index.root.jsx
```jsx
<UX
                                            id="quarter"
                                            defaultOption="true"
                                            defaultOptionLabelKey="selectonelbl"
                                            ref-table="QUARTER_OPTIONS"
                                            model="ib6SearchModel.quarter"
                                            optionLabel="display"
                                            optionValue="code"
                                            type="select"
                                            labelKey="quarterlbl"
                                            readOnly={false}
                                            aria-label="quarterSelectFromDropdownAriaLabel"
                                            required
                                            labelSubstituteText={LabelErrors.translate(
                                                'quarterlbl',
                                            )}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}
                                        />
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\IB6OutgoingSummary\#index.root.jsx
```jsx
<UX
                                            id="state"
                                            defaultOption="true"
                                            defaultOptionLabelKey="alllbl"
                                            ref-table="STATE_PRVNC"
                                            model="ib6SearchModel.stateCd"
                                            optionLabel="display"
                                            optionValue="code"
                                            type="select"
                                            labelKey="statelbl"
                                            readOnly={false}
                                            aria-label="stateSelectFromDropdownAriaLabel"
                                        />
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\IB6OutgoingSummary\#index.root.jsx
```jsx
<UX
                                            id="paymentStatus"
                                            defaultOption="true"
                                            defaultOptionLabelKey="alllbl"
                                            ref-table="IB6_PMT_STATUS_OUT"
                                            model="ib6SearchModel.payType"
                                            optionLabel="display"
                                            optionValue="code"
                                            type="select"
                                            labelKey="paymentlbl"
                                            readOnly={false}
                                            aria-label="payStatusSelectFromDropdownAriaLabel"
                                        />
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\IssueTypesSubTypesRating\#index.root.jsx
```jsx
<UX
                    type="select"
                    sectionType="span"
                    optionLabel="display"
                    optionValue="code"
                    ariaLabelText={Util.getLabelValue('ratinglbl')}
                    list="wkflScanSourceCdList"
                    model={`getIssueTypeSubTypeRatings[${indexData}].complexity`}
                    class="w-100 ux-mobile-select-width"
                >
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\MainProgramSearch\#index.root.jsx
```jsx
<UX
                                    defaultOption="true"
                                    readOnly={false}
                                    id="selectOptionLbl"
                                    model="duaProgramViewModel.prgmType"
                                    required
                                    optionLabel="selectoption"
                                    optionValue="CODE"
                                    type="select"
                                    defaultOptionLabelKey="pickanoption"
                                    className="dtmb-form-input dtmb-required-field"
                                    ariaLabelText="selectoptionlbl"
                                    labelKey="selectoptionlbl"
                                    labelSubstituteText={LabelErrors.translate('programrequired')}
                                    errormessages={{ required: 'common_mandatory_validation' }}
                                    ref-table="PRGM_TYPE">
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\WorksharePlanSearch\#index.root.jsx
```jsx
<UX
                                defaultOption="true"
                                ref-table="WKS_PLAN_STATUS"
                                model="WorksharePlanSearchModel.PlanStatus"
                                type="select"
                                readOnly={false}
                                labelKey="PlanStatuslbl"
                                arialabel="Plan Status"
                                aria-describedby="planstatus-desc"
                                className=""
                                defaultOptionLabelKey="selectOptionlbl"
                                required=""
                                change=""
                            />
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\ViewAndMaintain\ChildSupportAddModify\#index.root.jsx
```jsx
<UX
                                // id="status"
                                defaultOption="true"
                                ariaLabelText={Util.getLabelValue('statuslabel')}
                                list="statusList"
                                defaultOptionLabelKey="pickanoption"
                                optionLabel="description"
                                optionValue="code"
                                model="childSupportDetails.statusCD"
                                type="select"
                                labelKey="statuslabel"
                                required
                                errormessages={{
                                    required: 'common_mandatory_validation',
                                }}
                                labelSubstituteText={LabelErrors.translate('statuslabel')}>
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\ViewAndMaintain\TRA\AddExtenuatingDetails\#index.root.jsx
```jsx
<UX
                            type="select"
                            defaultOption="true"
                            id="drpdownStatus"
                            defaultOptionLabelKey="pickanoption"
                            model="extenuatingDetailsViewModel.status"
                            labelKey="status"
                            aria-describedby="Status1-error"
                            labelSubstituteText={labelErrors.translate('Status1')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}
                            required
                            change
                            ref-table="TRA_TRAINING_ST">
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\ViewAndMaintain\ContactInformation\Summary\#index.root.jsx
```jsx
<UX
                                        list="ALL_LANGUAGES"
                                        model="EditInfoModel.prefLanguage1CD"
                                        type="select"
                                        defaultOptionLabelKey="pickanoption"
                                        ariaLabelText="Preferred Languages"
                                        optionLabel="display"
                                        optionValue="code"
                                        required
                                        labelKey="preferredlanguageslbl"
                                        labelSubstituteText={LabelErrors.translateRemovingQuesNumberFromStarting(
                                            'preferredlanguageslbl',
                                        )}
                                        errormessages={{
                                            required: 'common_mandatory_validation',
                                        }}>
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\Staff\Administration\MessageBoard\#Index.root.jsx
```jsx
<UX
                                type="select"
                                optionLabel="code"
                                optionValue="value"
                                list="list"
                                ariaLabelText="Begin Time-Select A M or P M"
                                model="msgBoardSave.beginAmPm">
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\Staff\Administration\MessageBoard\#Index.root.jsx
```jsx
<UX
                                type="select"
                                defaultOption="false"
                                optionLabel="code"
                                ariaLabelText="End Time-Select A M or P M"
                                optionValue="value"
                                list="list"
                                model="msgBoardSave.endAmPm">
```

---

## ADA COMPLIANT PATTERN (select) from app\src\Pages\RTAA\ContactInformation\#index.root.jsx
```jsx
<UX

                                    defaultOption="true"
                                    list="ALL_LANGUAGES"
                                    model="contactInformationViewModel.prefLanguage1Cd"
                                    type="select"
                                    defaultOptionLabelKey="pickanoption"
                                    placeholder={Util.getLabelValue('select')}
                                    ariaLabelText={Util.getLabelValue('langpref') + " " + Util.getLabelValue('PreferredLanguage')}
                                    optionLabel="description"
                                    optionValue="code"
                                    className="pb-3 pt-0 hideCustomLabel"
                                    required={
                                        AppContext.model.getValue(
                                            'contactInformationViewModel.prefLanguage1Cd',
                                        )
                                    }
                                    change={preferredLanguageValidationpref}
                                    labelSubstituteText={LabelErrors.translate('langpref')}
                                    errormessages={{ required: 'common_mandatory_validation' }}>
```