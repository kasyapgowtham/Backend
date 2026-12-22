# ADA examples for Lift <UX type="checkboxGroup">

---

## ADA FIX (checkboxGroup) from app/src/Pages/IB5Response/#index.root.jsx
BEFORE:
```jsx
                                        showRemaining={false}
                                    />
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                    </UX>
                    <UX type="row">
                        <UX type="column" className="ml-3 col-sm-12 programclass">
                            <UX
                                labelKey="programtypelbl"
                                id="programType"
                                type="checkboxGroup"
                                ariaLabelText="Program Type List of 5 items"
                                disabled={!AppContext.model.getValue('isNew')}
                                className="checkBoxGroupTextAlign align-checkbox-horizontal "
                                vertical-align="false">
                                <UX type="section" sectionType="div" className="checkBoxTextAlign">
```
AFTER (ADA compliant):
```jsx
                                        showRemaining={false}
                                    />
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="row">
                        <UX type="column" className="ml-3 col-sm-12 programclass">
                            <UX
                                labelKey="programtypelbl"
                                id="programType"
                                role="group"
                                type="checkboxGroup"
                                ariaLabelText="Program Type List of 5 items"
                                disabled={!AppContext.model.getValue('isNew')}
                                className="checkBoxGroupTextAlign align-checkbox-horizontal "
                                vertical-align="false">
                                <UX type="section" sectionType="div" className="checkBoxTextAlign">
```

---

## ADA FIX (checkboxGroup) from app/src/Pages/ViewAndMaintain/WithdrawClaimRequest/#index.root.jsx
BEFORE:
```jsx
                    <UX type="row" class="instrution-alignment">
                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                    </UX>

                    <UX type="row">
                        <UX
                            ariaLabelText={Util.getLabelValue('ariaWithdrawClaimRequestRSN')}
                            labelKey="withdrawclaimreqrsn"
                            type="checkboxGroup"
                            className="checkBoxGroupTextAlign"
                            vertical-align="false">
                            {AppContext.model
                                .getValue('withdrawClaimReqRsns')
                                ?.map((withdrawClaimRsn, index) => {
                                    return (
                                        <UX
                                            type="section"
                                            sectionType="div"
                                            className="checkBoxTextAlign">
                                            <UX
```
AFTER (ADA compliant):
```jsx
                    <UX type="row" class="instrution-alignment">
                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                    </UX>

                    <UX type="row">
                        <UX
                            ariaLabelText={withdrawReasonGroupAriaLabel}
                            labelKey="withdrawclaimreqrsn"
                            type="checkboxGroup"
                            className="checkBoxGroupTextAlign"
                            vertical-align="false">
                             {withdrawClaimReqRsns?.map((withdrawClaimRsn, index) => {
                                    return (
                                        <UX
                                            type="section"
                                            sectionType="div"
                                            className="checkBoxTextAlign">
                                            <UX
```

---

## ADA FIX (checkboxGroup) from app/src/Pages/IB5Response/#index.root.jsx
BEFORE:
```jsx
                    <UX type="row">
                        <UX type="column" className="ml-3 col-sm-12">
                            <UX
                                labelKey="programtypelbl"
                                id="programType"
                                type="checkboxGroup"
                                ariaLabelText="Program Type List of 4 items"
                                disabled={!AppContext.model.getValue('isNew')}
                                className="checkBoxGroupTextAlign align-checkbox-horizontal "
                                vertical-align="false">
                                <UX type="section" sectionType="div" className="checkBoxTextAlign">
                                    <UX
                                        id="ui"
```
AFTER (ADA compliant):
```jsx
                    <UX type="row">
                        <UX type="column" className="ml-3 col-sm-12">
                            <UX
                                labelKey="programtypelbl"
                                id="programType"
                                type="checkboxGroup"
                                ariaLabelText="Program Type List of 5 items"
                                disabled={!AppContext.model.getValue('isNew')}
                                className="checkBoxGroupTextAlign align-checkbox-horizontal "
                                vertical-align="false">
                                <UX type="section" sectionType="div" className="checkBoxTextAlign">
                                    <UX
                                        id="ui"
```

---

## ADA FIX (checkboxGroup) from app/src/Pages/DUA/IdentifyAffectedEmployment/#index.root.jsx
BEFORE:
```jsx
                            className="ux-error-msg error-message-top"
                            id="fieldError"
                            showIf={AppContext.model.getValue('isInvalid')}
                            symbol="error"
                            type="fieldError"
                            labelKey="requiredField"></UX>
                        <p id="describeid" className="sr-only" aria-hidden="true">Group start</p>
                        <UX

                            type="checkboxGroup"
                            labelKey="employersidentifiedpara"

                        >
                            <UX type="section" sectionType="div" id="countycheckboxgroupid" role="group" aria-describedby="describeid">
                                {AppContext.model.getValue('duaEffectedEmployerViewModel')?.map((item, index) => (
                                    <UX
                                        id={`duaEffectedEmployerViewModel[${index}].claimEmprID`}
                                        type="checkbox"
                                        text={item.emprNA}
                                        ariaLabelText={item.emprNA}
```
AFTER (ADA compliant):
```jsx
                            className="ux-error-msg error-message-top"
                            id="fieldError"
                            showIf={AppContext.model.getValue('isInvalid')}
                            symbol="error"
                            type="fieldError"
                            labelKey="requiredField"></UX>
                        <p id="describeid" className="sr-only" >{Util.getLabelValue('groupof') + ' ' + AppContext.model.getValue('duaEffectedEmployerViewModel')?.length + ' ' + Util.getLabelValue('checkbox')}</p>
                        <UX

                            type="checkboxGroup"
                            labelKey="employersidentifiedpara"
                          
                            >
                            <div role="group" aria-describedby="describeid">
                                {AppContext.model.getValue('duaEffectedEmployerViewModel')?.map((item, index) => (
                                    <UX
                                        id={`duaEffectedEmployerViewModel[${index}].claimEmprID`}
                                        type="checkbox"
                                        text={item.emprNA}
                                        ariaLabelText={item.emprNA}
```

---

## ADA FIX (checkboxGroup) from app/src/Pages/BenefitModule/MultiClaimantFactFindingSummary/MultiClaimantFactFindingSummary.jsx
BEFORE:
```jsx
            </UX>
        </UX>
    );

    selectChkbox = (index, row) => (
        <UX
            type="checkbox"
            labelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('from')} ${row.userName}`}
            className="pl-4 hideCustomLabel"
            model={`selectChkbox.selectedRow`} />
    );

    getFFRecpientCodes = async () => {
        const SourceCD = Lift.Helper.getRefTableData('FF_RECIPIENT_CODES');
        if (SourceCD) {
            const SourceCDResultsData = SourceCD.filter(
                (e) =>
                    e.code !== appConstant.ADDR &&
```
AFTER (ADA compliant):
```jsx
            </UX>
        </UX>
    );

    selectChkbox = (index, row) => (
        <UX
            id={`selectNote_${row.$id}`}
            type="checkboxGroup"
            labelKey={`${row.userName}`}
            className="pl-4 legendRemove"
            model={`notesummarytable.selectedRow`}>
            <UX
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('from')} ${row.userName}`}
                type="checkbox"
                value={row} />
        </UX>
    );

    selectAllNotesCheckbox = () => {
        const notesData = AppContext.model.getValue('notesummarytable') || [];
        const selectedRow = AppContext.model.getValue('notesummarytable.selectedRow') || [];
        const allSelected = notesData.length > 0 && notesData.length === selectedRow.length;

        if (allSelected) {
            AppContext.model.setValue('notesummarytable.selectedRow', []);
        } else {
            AppContext.model.setValue('notesummarytable.selectedRow', [...notesData]);
        }
    };

    getFFRecpientCodes = async () => {
        const SourceCD = Lift.Helper.getRefTableData('FF_RECIPIENT_CODES');
        if (SourceCD) {
            const SourceCDResultsData = SourceCD.filter(
                (e) =>
                    e.code !== appConstant.ADDR &&
```

---

## ADA FIX (checkboxGroup) from app/src/Pages/Correspondence/ManageCorrespondence/#index.root.jsx
BEFORE:
```jsx
                <UX
                    showIf={item.displayName !== Lift.Application.AppConstants.FREQUENT_SEARCH}
                    model="selectCorrs"
                    type="checkboxGroup"
                    labelKey="searchresult"
                    className="checkBoxGroupTextAlign hideCustomLabel margin-alignment-top"
                    vertical-align="false">
                    {item.bucketList?.map((keys) => getBucketList(keys, item))}
                </UX>
            </UX>
        );
    };
```
AFTER (ADA compliant):
```jsx
                <UX
                    showIf={item.displayName !== Lift.Application.AppConstants.FREQUENT_SEARCH}
                    model="selectCorrs"
                    type="checkboxGroup"
                    labelKey="searchresult"
                    className="checkBoxGroupTextAlign hideCustomLabel margin-alignment-top"
                    aria-label={groupAriaLabel}
                    vertical-align="false">
                    {item.bucketList?.map((keys) => getBucketList(keys, item))}
                </UX>
            </UX>
        );
    };
```

---

## ADA FIX (checkboxGroup) from app/src/Pages/ViewAndMaintain/WithdrawClaimRequest/#index.root.jsx
BEFORE:
```jsx
                    <UX type="row" class="instrution-alignment">
                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                    </UX>

                    <UX type="row">
                        <UX
                            arialabelledby="wdwClaimCheckbox"
                            labelKey="withdrawclaimreqrsn"
                            type="checkboxGroup"
                            labelKey="withdrawclaimreqrsn"
                            className="checkBoxGroupTextAlign hideCustomLabel"
                            vertical-align="false">
                            {AppContext.model

                                .getValue('withdrawClaimReqRsns')

                                ?.map((withdrawClaimRsn, index) => {
```
AFTER (ADA compliant):
```jsx
                    <UX type="row" class="instrution-alignment">
                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                    </UX>

                    <UX type="row">
                        <UX
                            
                            ariaLabelText={Util.getLabelValue('ariaWithdrawClaimRequestRSN')}
                            labelKey="withdrawclaimreqrsn"
                            type="checkboxGroup"
                            labelKey="withdrawclaimreqrsn"
                            className="checkBoxGroupTextAlign "
                            vertical-align="false">
                            {AppContext.model

                                .getValue('withdrawClaimReqRsns')

                                ?.map((withdrawClaimRsn, index) => {
```

---

## ADA FIX (checkboxGroup) from app/src/Pages/Benefits/Search/UCXandUCFETransactionSearch/#index.root.jsx
BEFORE:
```jsx
                                        <fieldset key={item.categoryName} className="mb-3">
                                            <UX
                                                id={"SelectTransaction" + index}
                                                model="selectTransactions"
                                                type="checkboxGroup"
                                                labelText={item.displayName}
                                                className="checkBoxGroupTextAlign "
                                                vertical-align="false"
                                            >
                                                {item?.bucketList?.filter((keys) => keys.key !== "").map((keys) => {
                                                    const checkboxId = `${item.categoryName}-${keys.key}`.replace(/\s+/g, '-');
                                                    return (
                                                        <div key={checkboxId} className="checkbox-wrapper">
```
AFTER (ADA compliant):
```jsx
                                        <fieldset key={item.categoryName} className="mb-3">
                                            <UX
                                                id={"SelectTransaction" + index}
                                                model="selectTransactions"
                                                type="checkboxGroup"
                                                labelText={item.displayName}
                                                ariaLabelText={item.displayName + ' ' + Util.getLabelValue('groupofitems').replace('{count}', item?.bucketList?.filter((keys) => keys.key !== "")?.length)}
                                                className="checkBoxGroupTextAlign"
                                                vertical-align="false"
                                            >
                                                {item?.bucketList?.filter((keys) => keys.key !== "").map((keys) => {
                                                    const checkboxId = `${item.categoryName}-${keys.key}`.replace(/\s+/g, '-');
                                                    return (
                                                        <div key={checkboxId} className="checkbox-wrapper">
```

---

## ADA FIX (checkboxGroup) from app/src/Pages/Benefits/NonMonetary/Appeal/ManageAppealParticipants/#index.root.jsx
BEFORE:
```jsx
                {row.displayPartyNA}
            </UX>
        );
    };

    const checkboxData = (column, row, index) => {
        const checkboxId = `checkbox-${index}-${row.id || row.$id || index}`;
        return (
            <UX
                type="checkboxGroup"
                labelText={`${Util.getLabelValue('select')} ${row.displayPartyNA}`}
                className="hideCustomLabel"
                model="updateAppealantdetails.selectedRows"
            >
                <UX
                    id={checkboxId}
                    type="checkbox"
                    ariaLabelText={Util.getLabelValue('select')}
                    change={() => {
                        const selectedRows = AppContext.model.getValue(
                            'updateAppealantdetails.selectedRows',
                        );
                        AppContext.model.setValue('selectedRowCount', selectedRows.length);
                    }}
                    value={row}
                />
            </UX>
        );
    };

    const statusCd = (column, row, index) => {
        return (
            <UX type="para" id={`statusCd${row.$id}`} className="mb-0">
```
AFTER (ADA compliant):
```jsx
                {row.displayPartyNA}
            </UX>
        );
    };

    const checkboxData = (column, row, index) => {
        const allRows = AppContext.model.getValue('appealPartiesViewModel') || [];

        if (!allRows || allRows.length === 0) {
            return <UX id={`checkboxData_${index}`} type="checkbox" disabled />;
        }
        let rowIndex = allRows
            .map((role) => role.$id)
            .indexOf(row.$id);
        return (
            <UX
                id={`checkboxData_${rowIndex}`}
                type="checkbox"
                ariaLabelText={Util.getLabelValue('select')}
                change={() => {
                    const selectedRows = allRows.filter(item => item.isSelected);
                    AppContext.model.setValue('selectedRowCount', selectedRows.length);
                    AppContext.model.setValue('updateAppealantdetails.selectedRows', selectedRows);
                }}
                model={`appealPartiesViewModel[${rowIndex}].isSelected`}></UX>
        );
    };

    const statusCd = (column, row, index) => {
        return (
            <UX type="para" id={`statusCd${row.$id}`} className="mb-0">
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\IB5\#index.root.jsx
```jsx
<UX
                            labelKey="programtypelbl"
                            id="programType"
                            ariaLabelText={Util.getLabelValue('programtypelbl')}
                            type="checkboxGroup"
                            className="checkBoxGroupTextAlign checkbox-group-vertical"
                            vertical-align="true">
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\IB5Response\#index.root.jsx
```jsx
<UX
                                labelKey="programtypelbl"
                                id="programType"
                                role="group"
                                type="checkboxGroup"
                                ariaLabelText="Program Type List of 5 items"
                                disabled={!AppContext.model.getValue('isNew')}
                                className="checkBoxGroupTextAlign align-checkbox-horizontal "
                                vertical-align="false">
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\UCXandUCFETransactionSearch\#index.root.jsx
```jsx
<UX
                                                id={"SelectTransaction" + index}
                                                model="selectTransactions"
                                                type="checkboxGroup"
                                                labelText={item.displayName}
                                                ariaLabelText={item.displayName + ' ' + Util.getLabelValue('groupofitems').replace('{count}', item.bucketList?.filter((keys) => keys.key !== "")?.length)}
                                                className="checkBoxGroupTextAlign"
                                                vertical-align="false"
                                            >
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\ViewAndMaintain\WithdrawClaimRequest\#index.root.jsx
```jsx
<UX
                            ariaLabelText={withdrawReasonGroupAriaLabel}
                            labelKey="withdrawclaimreqrsn"
                            type="checkboxGroup"
                            className="checkBoxGroupTextAlign"
                            vertical-align="false">
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\Revenue\FieldAudit\SpecialInvestigationResult\#Index.root.jsx
```jsx
<UX
                                        type="checkboxGroup"
                                        disabled={AppContext.model.getValue('rowData.StatusCd') === Lift.Application.AppConstants.CLOSEDSTATUS}
                                        ariaLabelText="Law List of 10 items"
                                        className="checkBoxGroupTextAlign pl-5 pt-0 mt-0 lawcheckboxes"
                                        showIf={
                                            AppContext.model.getValue(
                                                'SplInvsResult.chooseCorrespondence',
                                            ) === 'coverdservices' ||
                                            AppContext.model.getValue(
                                                'SplInvsResult.chooseCorrespondence',
                                            ) === 'notcoveredServices'
                                        }>
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\Revenue\FieldAudit\ConductFieldAudit\ConductAudit\5200ACorrespondence\#Index.root.jsx
```jsx
<UX
                            type="checkboxGroup"
                            className="checkBoxGroupTextAlign pl-5 pt-0 mt-0 lawcheckboxes"
                            ariaLabelText="Law" labelKey="law"
                        >
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\Revenue\Collections\WriteOffBatch\WriteoffBatchParameter\#Index.root.jsx
```jsx
<UX
                                    type="checkboxGroup"
                                    vertical-align="true"
                                    required
                                    ariaLabelText={Util.getLabelValue("debtType")}
                                    model="writeoffBatchParam.debtTypes"
                                    errormessages={{ required: 'common_mandatory_validation' }}
                                    labelSubstituteText={LabelErrors.translate('debtTypeErrr')}>
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\Correspondence\ManageCorrespondence\#index.root.jsx
```jsx
<UX
                    showIf={item.displayName !== Lift.Application.AppConstants.FREQUENT_SEARCH}
                    model="selectCorrs"
                    type="checkboxGroup"
                    className="checkBoxGroupTextAlign hideCustomLabel margin-alignment-top legendRemove"
                    data-group-label={`${item.displayName} (${groupCountText})`}
                    data-group-count={groupCountText}
                    ariaLabelText={groupAriaLabel}
                    aria-label={`${item.displayName}, ${groupCountText}`}
                    aria-labelledby={groupLabelId}
                    aria-describedby={groupCountId}
                    vertical-align="false">
```

---

## ADA COMPLIANT PATTERN (checkboxGroup) from app\src\Pages\Common\MOU\Participants\ViewParticipants\#Index.root.jsx
```jsx
<UX
                            id="complianceFiles"
                            labelKey=""
                            model="selectedCompliance"
                            type="checkboxGroup"
                            ariaLabelText="Compliance Training Documents of 8 checkboxes"
                            vertical-align="true">
```