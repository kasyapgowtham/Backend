# ADA examples for Lift <UX type="radioGroup">

---

## ADA FIX (radioGroup) from app/src/Pages/ReactivateAccount/EmploymentDetails/InStateEmploymentDetails/#index.root.jsx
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

## ADA FIX (radioGroup) from app/src/Pages/ReactivateAccount/EmploymentDetails/JobTitleSearchModal/Index.jsx
BEFORE:
```jsx
                }, 100)
            }
        }
    };
    const socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" value={JSON.stringify(row)} ariaLabelText = { Util.getLabelValue('jobtitle') + ' ' + row.title} ></UX>
        </UX>
    );
    const updateOccuData = () => {
        let row = JSON.parse(AppContext.model.getValue('selectedRow'));
        AppContext.model.setValue('emprSave.jobTitle', row.title);
        AppContext.model.setValue('emprSave.primarySocCD', row.socCD);
```
AFTER (ADA compliant):
```jsx
                }, 100)
            }
        }
    };
    const socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" value={JSON.stringify(row)} ariaLabelText={Util.getLabelValue('jobtitle') + ' ' + row.title} ></UX>
        </UX>
    );
    const updateOccuData = () => {
        let row = JSON.parse(AppContext.model.getValue('selectedRow'));
        AppContext.model.setValue('emprSave.jobTitle', row.title);
        AppContext.model.setValue('emprSave.primarySocCD', row.socCD);
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/AnnualIncomeTaxForm/#index.root.jsx
BEFORE:
```jsx
                            <UX type="column">
                                <UX
                                    labelKey="taxrtnform"
                                    model="annualIncomeTaxFormViewModel.taxFrmCD"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    name="taxfrmgroup"
                                    required
                                    vertical-align="true"
                                    labelSubstituteText={{
                                        previousyear: AppContext.model.getValue('previousyear'),
                                        fieldName: Util.getLabelValue('taxrtnform')
```
AFTER (ADA compliant):
```jsx
                            <UX type="column">
                                <UX
                                    labelKey="taxrtnform"
                                    model="annualIncomeTaxFormViewModel.taxFrmCD"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('taxrtnform')}
                                    name="taxfrmgroup"
                                    required
                                    vertical-align="true"
                                    labelSubstituteText={{
                                        previousyear: AppContext.model.getValue('previousyear'),
                                        fieldName: Util.getLabelValue('taxrtnform')
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/AnnualIncomeTaxForm/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                        <UX type="row">
                            <UX type="column">
                                <UX
                                    labelKey="jointtaxrtn"
                                    type="radioGroup"
                                    required
                                    model="annualIncomeTaxFormViewModel.jointRtrnIn"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    labelSubstituteText={labelErrors.translate('jointtaxrtn')}
                                    errormessages={{
```
AFTER (ADA compliant):
```jsx
                        </UX>
                        <UX type="row">
                            <UX type="column">
                                <UX
                                    labelKey="jointtaxrtn"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('jointtaxrtn')}
                                    required
                                    model="annualIncomeTaxFormViewModel.jointRtrnIn"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    labelSubstituteText={labelErrors.translate('jointtaxrtn')}
                                    errormessages={{
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/AnnualIncomeTaxForm/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                        <UX type="row">
                            <UX type="column">
                                <UX
                                    labelKey="dependenttaxrtn"
                                    type="radioGroup"
                                    required
                                    model="annualIncomeTaxFormViewModel.clmnDpntCD"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    labelSubstituteText={{
                                        previousyear: AppContext.model.getValue('previousyear'),
```
AFTER (ADA compliant):
```jsx
                        </UX>
                        <UX type="row">
                            <UX type="column">
                                <UX
                                    labelKey="dependenttaxrtn"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('dependenttaxrtn')}
                                    required
                                    model="annualIncomeTaxFormViewModel.clmnDpntCD"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    labelSubstituteText={{
                                        previousyear: AppContext.model.getValue('previousyear'),
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/AnnualIncomeTaxForm/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                        <UX type="row">
                            <UX type="column">
                                <UX
                                    labelKey="privateins"
                                    model="annualIncomeTaxFormViewModel.pvtIncPrcIn"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    vertical-align="false"
                                    required
                                    ref-table="YESNO"
                                    errormessages={{
```
AFTER (ADA compliant):
```jsx
                        </UX>
                        <UX type="row">
                            <UX type="column">
                                <UX
                                    labelKey="privateins"
                                    model="annualIncomeTaxFormViewModel.pvtIncPrcIn"
                                    ariaLabelText={Util.getLabelValue('privateins')}
                                    radioStyle="radio"
                                    type="radioGroup"
                                    vertical-align="false"
                                    required
                                    ref-table="YESNO"
                                    errormessages={{
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/AnnualIncomeTaxForm/#index.root.jsx
BEFORE:
```jsx
                            <UX type="column">
                                <UX
                                    labelKey="supplementalbenefit"
                                    model="annualIncomeTaxFormViewModel.suppUnemBftIn"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    vertical-align="false"
                                    required
                                    ref-table="YESNO"
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
```
AFTER (ADA compliant):
```jsx
                            <UX type="column">
                                <UX
                                    labelKey="supplementalbenefit"
                                    model="annualIncomeTaxFormViewModel.suppUnemBftIn"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('supplementalbenefit')}
                                    vertical-align="false"
                                    required
                                    ref-table="YESNO"
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="bspdemprlbl"
                                    labelKey="bspdemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.bspdEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="contemprlbltxt" className="bold-text" type="label" labelKey="contemprlbl" />
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="bspdemprlbl"
                                    labelKey="bspdemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('bspdemprlbl')}
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.bspdEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="contemprlbltxt" className="bold-text" type="label" labelKey="contemprlbl" />
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="contemprlbl"
                                    labelKey="contemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.contEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="nbaexistslbltxt" className="bold-text" type="label" labelKey="nbaexistslbl" />
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="contemprlbl"
                                    labelKey="contemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('contemprlbl')}
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.contEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="nbaexistslbltxt" className="bold-text" type="label" labelKey="nbaexistslbl" />
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="nbaexistslbl"
                                    labelKey="nbaexistslbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.nbaExistIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="nbaexistslbl"
                                    labelKey="nbaexistslbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('nbaexistslbl')}
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.nbaExistIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="protesttimelylbl"
                                    labelKey="protesttimelylbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.protestTimelyIn"></UX>
                            </UX>
                        </UX>
                    </UX>
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="protesttimelylbl"
                                    labelKey="protesttimelylbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('protesttimelylbl')}
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.protestTimelyIn"></UX>
                            </UX>
                        </UX>
                    </UX>
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/WorkLocationandOwnership/#Index.root.jsx
BEFORE:
```jsx
                        <UX type="row">
                            <UX
                                id="empsearch"
                                model="duaWorkLocAndOwnerViewModel.businessTypeCD"
                                labelKey="selectypeofbusinesslbl"
                                name="searchdua"
                                ariaLabelText= {Util.getLabelValue('selectypeofbusinesslbl')}
                                radioStyle="radio"
                                type="radioGroup"
                                vertical-align="true"
                                className="radio-group-vertical"
                                required
                                labelSubstituteText={LabelErrors.translate(
```
AFTER (ADA compliant):
```jsx
                        <UX type="row">
                            <UX
                                id="empsearch"
                                model="duaWorkLocAndOwnerViewModel.businessTypeCD"
                                labelKey="selectypeofbusinesslbl"
                                name="searchdua"
                                ariaLabelText={Util.getLabelValue('selectypeofbusinesslbl')}
                                radioStyle="radio"
                                type="radioGroup"
                                vertical-align="true"
                                className="radio-group-vertical"
                                required
                                labelSubstituteText={LabelErrors.translate(
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                                <UX id="contemprlbltxt" className="bold-text" type="label" labelKey="contemprlbl" />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="contemprlbl"
                                    labelKey="contemprlbl"
                                    ariaLabelText={Util.getLabelValue('contemprlbl')}
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.contEmprIn"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                <UX id="contemprlbltxt" className="bold-text" type="label" labelKey="contemprlbl" />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="contemprlbl"
                                    labelKey="contemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.contEmprIn"></UX>
                            </UX>
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                                <UX id="nbaexistslbltxt" className="bold-text" type="label" labelKey="nbaexistslbl" />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="nbaexistslbl"
                                    labelKey="nbaexistslbl"
                                    ariaLabelText={Util.getLabelValue('nbaexistslbl')}
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.nbaExistIn"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                <UX id="nbaexistslbltxt" className="bold-text" type="label" labelKey="nbaexistslbl" />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="nbaexistslbl"
                                    labelKey="nbaexistslbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.nbaExistIn"></UX>
                            </UX>
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                                />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="protesttimelylbl"
                                    labelKey="protesttimelylbl"
                                    ariaLabelText={Util.getLabelValue('protesttimelylbl')}
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.protestTimelyIn"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="protesttimelylbl"
                                    labelKey="protesttimelylbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.protestTimelyIn"></UX>
                            </UX>
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                    <UX type="column" className="col-12">
                        <UX
                            id="decision"
                            radioStyle="radio"
                            type="radioGroup"
                            labelKey="decisionhdr"
                            ariaLabelText={Util.getLabelValue('decisionhdr')}
                            name="decisionhdrgrp"
                            model="earnings.rationaleCD"
                            className="radio-group-vertical hideCustomLabel"
                            required={AppContext.model.getValue('earnings.protestTimelyIn') === 'Y' || (AppContext.model.getValue('earnings.protestTimelyIn') === 'N' && AppContext.model.getValue('earnings.lateProtestCD') === 'GC')}
                            errormessages={{
                                required: 'common_mandatory_validation',
```
AFTER (ADA compliant):
```jsx
                    <UX type="column" className="col-12">
                        <UX
                            id="decision"
                            radioStyle="radio"
                            type="radioGroup"
                            labelKey="decisionhdr"
                            name="decisionhdrgrp"
                            model="earnings.rationaleCD"
                            className="radio-group-vertical hideCustomLabel"
                            required={AppContext.model.getValue('earnings.protestTimelyIn') === 'Y' || (AppContext.model.getValue('earnings.protestTimelyIn') === 'N' && AppContext.model.getValue('earnings.lateProtestCD') === 'GC')}
                            errormessages={{
                                required: 'common_mandatory_validation',
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/WorkLocationandOwnership/#Index.root.jsx
BEFORE:
```jsx
                        <UX type="row">
                            <UX
                                id="empsearch"
                                model="duaWorkLocAndOwnerViewModel.businessTypeCD"
                                labelKey="selectypeofbusinesslbl"
                                name="searchdua"
                                ariaLabelText="Select the type of business"
                                radioStyle="radio"
                                type="radioGroup"
                                vertical-align="true"
                                className="radio-group-vertical"
                                required
                                labelSubstituteText={LabelErrors.translate(
```
AFTER (ADA compliant):
```jsx
                        <UX type="row">
                            <UX
                                id="empsearch"
                                model="duaWorkLocAndOwnerViewModel.businessTypeCD"
                                labelKey="selectypeofbusinesslbl"
                                name="searchdua"
                                ariaLabelText= {Util.getLabelValue('selectypeofbusinesslbl')}
                                radioStyle="radio"
                                type="radioGroup"
                                vertical-align="true"
                                className="radio-group-vertical"
                                required
                                labelSubstituteText={LabelErrors.translate(
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/WorkLocationandOwnership/#Index.root.jsx
BEFORE:
```jsx
                            <UX type="column" className="pl-0">
                                <UX
                                    labelKey="recalldtlbl"
                                    model="duaWorkLocAndOwnerViewModel.returnToWorkIN"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    ariaLabelText="Do you have a definite recall or return-to-work date"
                                    vertical-align="false"
                                    className="radio-group-horizontal"
                                    required
                                    ref-table="YESNO"
                                    labelSubstituteText={LabelErrors.translate('recalldtlbl')}
                                    errormessages={{
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="pl-0">
                                <UX
                                    labelKey="recalldtlbl"
                                    model="duaWorkLocAndOwnerViewModel.returnToWorkIN"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('recalldtlbllp')}
                                    vertical-align="false"
                                    className="radio-group-horizontal"
                                    required
                                    ref-table="YESNO"
                                    labelSubstituteText={LabelErrors.translate('recalldtlbl')}
                                    errormessages={{
```

---

## ADA FIX (radioGroup) from app/src/Pages/ViewAndMaintain/EmploymentDetails/AddEmployment/AddEmployment.jsx
BEFORE:
```jsx
        AppContext.model.setValue(
            'ShowJobSearchModal',
            !AppContext.model.getValue('ShowJobSearchModal'),
        );
    };

    socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${row.title}`} className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" value={JSON.stringify(row)}></UX>
        </UX>
    );
    submitRowData = () => {
        if (
            !AppContext.model.getValue('selectedRow') ||
            AppContext.model.getValue('selectedRow').length === Lift.Application.AppConstants.zero
        ) {
            AppContext.notification.error('key:selectError');
```
AFTER (ADA compliant):
```jsx
        AppContext.model.setValue(
            'ShowJobSearchModal',
            !AppContext.model.getValue('ShowJobSearchModal'),
        );
    };

    socCD = (index, row) => {
        const rowId = row?.$id ?? index?.$id ?? index;
        const title = row?.title ?? '';
        return(
            <UX id={`radio_${rowId}`} model="selectedRow" type="radioButton" value={JSON.stringify(row)} ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('occupationlbl')} ${title}`} />
        );
    };
    
    submitRowData = () => {
        if (
            !AppContext.model.getValue('selectedRow') ||
            AppContext.model.getValue('selectedRow').length === Lift.Application.AppConstants.zero
        ) {
            AppContext.notification.error('key:selectError');
```

---

## ADA FIX (radioGroup) from app/src/Pages/DUA/WorkLocationandOwnership/#Index.root.jsx
BEFORE:
```jsx
                                <UX
                                    id="ceaseddisaster"
                                    labelKey="ceaseddisasterlbl"
                                    model="duaWorkLocAndOwnerViewModel.ceasedEmpActIN"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    ariaLabelText="Have you ceased your regular employment activities as a direct result of the disaster"
                                    vertical-align="false"
                                    className="radio-group-horizontal"
                                    required
                                    ref-table="YESNO"
                                    labelSubstituteText={LabelErrors.translate('ceaseddisasterlbl')}
                                    errormessages={{
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    id="ceaseddisaster"
                                    labelKey="ceaseddisasterlbl"
                                    model="duaWorkLocAndOwnerViewModel.ceasedEmpActIN"
                                    radioStyle="radio"
                                    type="radioGroup"
                                    vertical-align="false"
                                    className="radio-group-horizontal"
                                    required
                                    ref-table="YESNO"
                                    labelSubstituteText={LabelErrors.translate('ceaseddisasterlbl')}
                                    errormessages={{
```

---

## ADA FIX (radioGroup) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                                    labelKey="protesttimelylbl"
                                />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="protesttimelylbl"
                                    labelKey="protesttimelylbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.protestTimelyIn"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                    labelKey="protesttimelylbl"
                                />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="protesttimelylbl"
                                    ariaLabelText={Util.getLabelValue('protesttimelylbl')}
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.protestTimelyIn"></UX>
                            </UX>
```

---

## ADA FIX (radioGroup) from app/src/Pages/IB5/#index.root.jsx
BEFORE:
```jsx
                        radioStyle="radio"
                        type="radioGroup"
                        vertical-align="true"
                        model="selectedRadioBtn"
                        className="hide-error radio-group-vertical"
                        required
                        name="ib5ExceptionReasonGroup"
                        errormessages={{ required: 'common_mandatory_validation', }}>
                        <UX labelKey="clmntelgbllbl" type="radioButton" value="detIssuedIn" />
                        <UX labelKey="clmntelgbldetlbl" type="radioButton" value="redetIssuedIn" />
                        <UX
                            labelKey="wagesinsufflbl"
```
AFTER (ADA compliant):
```jsx
                        radioStyle="radio"
                        type="radioGroup"
                        vertical-align="true"
                        model="selectedRadioBtn"
                        className="hide-error radio-group-vertical"
                        required
                        ariaLabelText={Util.getLabelValue('IB5DispositionHdr')}
                        name="ib5ExceptionReasonGroup"
                        errormessages={{ required: 'common_mandatory_validation', }}>
                        <UX labelKey="clmntelgbllbl" type="radioButton" value="detIssuedIn" />
                        <UX labelKey="clmntelgbldetlbl" type="radioButton" value="redetIssuedIn" />
                        <UX
                            labelKey="wagesinsufflbl"
```

---

## ADA FIX (radioGroup) from app/src/Pages/ApplicationInfra/EmailRecepients/#index.root.jsx
BEFORE:
```jsx
                    </UX>
                </UX>


                <UX type="row">
                    <p className="sr-only" id="radiocheckbox">{Util.getLabelValue('radiocheckactivate')}</p>
                    <div className="form-section-spacing" role='radiogroup' aria-label={AppContext.model.getValue('labelKey')}>
                        <div className="radio-group-horizontal">
                            <UX
                                id="defrec"
                                labelKey="defaultreceipts"
                                type="radioButton"
                                value="defrec"
                                model="defaultrec"
```
AFTER (ADA compliant):
```jsx
                    </UX>
                </UX>


                <UX type="row">
                    <p className="sr-only" id="radiocheckbox">{Util.getLabelValue('radiocheckactivate')}</p>
                    <div className="form-section-spacing">
                        <UX
                            type="radioGroup"
                            className="radio-group-horizontal"
                            labelKey="recepientSelectionlbl"
                            ariaLabelText={AppContext.model.getValue('labelKey')}>
                            <UX
                                id="defrec"
                                labelKey="defaultreceipts"
                                type="radioButton"
                                value="defrec"
                                model="defaultrec"
```

---

## ADA FIX (radioGroup) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition/#index.root.jsx
BEFORE:
```jsx
                    <UX
                        model="isSelectEmp"
                        radioStyle="radio"
                        type="radioGroup"
                        name="sateandnonstateemployer"
                        labelKey="selectOptionlbl"
                        arialabel={Util.getLabelValue('selectOptionlbl')}
                        className="hideCustomLabel mt-0"
                        click
                        vertical-align="false">
                        <UX
                            labelKey="stateemp"
                            id="stateemployer"
```
AFTER (ADA compliant):
```jsx
                    <UX
                        model="isSelectEmp"
                        radioStyle="radio"
                        type="radioGroup"
                        name="sateandnonstateemployer"
                        labelKey="selectOptionlbl"
                        ariaLabelText={Util.getLabelValue('selectOptionlbl')}
                        className="hideCustomLabel mt-0"
                        click
                        vertical-align="false">
                        <UX
                            labelKey="stateemp"
                            id="stateemployer"
```

---

## ADA FIX (radioGroup) from app/src/Pages/ReactivateAccount/EmploymentDetails/JobTitleSearchModal/Index.jsx
BEFORE:
```jsx
                }
                AppContext.model.setValue('ShowJobSearchGrid', true);
            }
        }
    };
    const socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow"  className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" name="occupation" value={JSON.stringify(row)} ariaLabelText = { Util.getLabelValue('jobtitle') + ' ' + row.title} ></UX>
        </UX>
    );
    const updateOccuData = () => {
        let row = JSON.parse(AppContext.model.getValue('selectedRow'));
        AppContext.model.setValue('emprSave.jobTitle', row.title);
        AppContext.model.setValue('emprSave.primarySocCD', row.socCD);
```
AFTER (ADA compliant):
```jsx
                }
                AppContext.model.setValue('ShowJobSearchGrid', true);
            }
        }
    };
    const socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" name="occupation" value={JSON.stringify(row)} ariaLabelText={Util.getLabelValue('jobtitle') + ' ' + row.title} ></UX>
        </UX>
    );
    const updateOccuData = () => {
        let row = JSON.parse(AppContext.model.getValue('selectedRow'));
        AppContext.model.setValue('emprSave.jobTitle', row.title);
        AppContext.model.setValue('emprSave.primarySocCD', row.socCD);
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Icon/IB4/IB4Response/#index.root.jsx
BEFORE:
```jsx
                                                'fulltimelbl',
                                            )}
                                            ref-table="YESNO">
                                        </UX>
                                    </UX>
                                </UX>
                                <UX type="row" className="col-sm-12">
                                    <UX type="column" className="col-12 col-md-6">
                                        <UX
                                            id="coveredEmployment"
                                            model="employerData.ucfeCvrdEmplIn"
                                            radioStyle="radio"
                                            type="radioGroup"
                                            labelKey="coveredemploymentlbl"
                                            ariaLabelText={Util.getLabelValue('coveredemploymentlbl')}
                                            disabled={!AppContext.model.getValue('isResponseNew')}
                                            vertical-align="false"
                                            labelSubstituteText={LabelErrors.translate(
                                                'coveredemploymentlbl',
                                            )}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}
                                            ref-table="YESNO">
                                        </UX>
                                    </UX>
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="lineBreak" />
                    <UX type="row">
                        <UX type="column">
```
AFTER (ADA compliant):
```jsx
                                                'fulltimelbl',
                                            )}
                                            ref-table="YESNO">
                                        </UX>
                                    </UX>
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="lineBreak" />
                    <UX type="row">
                        <UX type="column">
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Claims/TRAContinuedClaim/TRAInitialQuesAbleandAvailWaive/#index.root.jsx
BEFORE:
```jsx
                <UX type="column">
                    <UX type="row">
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="dtmb-instructional-text"></UX>
                    </UX>
                    <hr aria-hidden="true" />
                    <UX type="row">
                        <UX type="column" className="pl-0">
                            <UX type="header" size="1" className="dtmb-h1-heading" labelKey="ableavailablequestionheader"></UX>
                            <UX type="row" className="col-12">
                                <UX type="column">
                                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                </UX>
                            </UX>

                        </UX>
                    </UX>
                    <UX type="row">
                        <UX
                            type="radioGroup"
                            model="intialQuestionViewModel.ableIn"
                            required
                            labelKey="questiontwo"
                            vertical-align="false"
```
AFTER (ADA compliant):
```jsx
                <UX type="column">
                    <UX type="row">
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="pageSmallHeaderBlue"></UX>
                    </UX>
                    <hr className="ux-horizontal mt-1 mb-1" aria-hidden="true"></hr>
                    <UX type="header" size="1" labelKey="ableavailablequestionheader"></UX>
                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                    <UX type="row" className="mt-n3">
                        <UX
                            type="radioGroup"
                            model="intialQuestionViewModel.ableIn"
                            required
                            labelKey="questiontwo"
                            vertical-align="false"
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Claims/TRAContinuedClaim/TRAInitialQuesAddIncomeWaive/#index.root.jsx
BEFORE:
```jsx
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="YESNO">
            <UX type="card">
                <UX type="column">
                    <UX type="row" className="page-header-section">
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="page-title"></UX>
                    </UX>
                    <hr aria-hidden="true" />
                    <UX type="section" sectionType="div">
                        <UX type="header" size="1" labelKey="addincomequestionheader" className="content-section-header"></UX>
                        <UX type="row" className="col-12">
                            <UX type="column">
                                <UX type="para" labelKey="requiredinstructionaltext"></UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="section" sectionType="div" className="radio-horizontal-layout">
                        <UX
                            type="radioGroup"
                            model="intialQuestionViewModel.holidayWagesIn"
                            required
                            ref-table="YESNO"
```
AFTER (ADA compliant):
```jsx
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="YESNO">
            <UX type="card">
                <UX type="column">
                    <UX type="row">
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="pageSmallHeaderBlue"></UX>
                    </UX>
                    <hr className="ux-horizontal mt-1 mb-1" aria-hidden="true"></hr>
                    <UX type="header" size="1" labelKey="addincomequestionheader"></UX>
                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                    <UX type="section" sectionType="div" className="radio-horizontal-layout">
                        <UX
                            type="radioGroup"
                            model="intialQuestionViewModel.holidayWagesIn"
                            required
                            ref-table="YESNO"
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Claims/TRAContinuedClaim/TRAInitialQuesEmpDetailsWaive/#index.root.jsx
BEFORE:
```jsx
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="pageSmallHeaderBlue"></UX>
                    </UX>
                    <hr aria-hidden="true" />
                    <UX type="row">
                        <UX type="column" className="pl-0">
                            <UX type="header" size="1" labelKey="empinitialquestionheader"></UX>
                            <UX type="row" className="col-12">
                                <UX type="column">
                                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                </UX>
                            </UX>

                        </UX>
                    </UX>
                    <UX type="row">
                        <UX type="section" className="requiredlabel" labelKey="questionone"></UX>
                    </UX>
                    <UX type="row">
                        <UX type="section" labelKey="reportworktxt"></UX>
                    </UX>
                    <UX type="row">
                        <UX type="section" labelKey="stattext"></UX>
```
AFTER (ADA compliant):
```jsx
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="pageSmallHeaderBlue"></UX>
                    </UX>
                    <hr className="ux-horizontal mt-1 mb-1" aria-hidden="true"></hr>
                    <UX type="header" size="1" labelKey="empinitialquestionheader"></UX>
                    <UX type="para" labelKey="requiredinstructionaltext" className="mb-3"></UX>
                    <UX type="row" className="mt-n3">
                        <UX type="radioGroup" required labelKey="questionone"></UX>
                    </UX>
                    <UX type="row">
                        <UX type="section" labelKey="reportworktxt"></UX>
                    </UX>
                    <UX type="row">
                        <UX type="section" labelKey="stattext"></UX>
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Claims/TRAContinuedClaim/TRAInitialQuesWorkSearchWaive/#index.root.jsx
BEFORE:
```jsx
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="pageSmallHeaderBlue"></UX>
                    </UX>
                    <hr aria-hidden="true" />
                    <UX type="row" className="pl-0">

                        <UX type="header" size="1" labelKey="worksearchheader"></UX>
                        <UX type="row" className="col-12">
                            <UX type="column">
                                <UX type="para" labelKey="requiredinstructionaltext"></UX>
                            </UX>
                        </UX>


                    </UX>
                    <UX type="row" >
                        <UX type="column" className="pl-0">
                            <UX
                                labelKey="questionone"
                                model="intialQuestionViewModel.lookForWorkIn"
                                radioStyle="radio"
                                type="radioGroup"
```
AFTER (ADA compliant):
```jsx
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="pageSmallHeaderBlue"></UX>
                    </UX>
                    <hr className="ux-horizontal mt-1 mb-1" aria-hidden="true"></hr>
                    <UX type="header" size="1" labelKey="worksearchheader"></UX>
                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                    <UX type="row" className="mt-n3">
                        <UX type="column" className="pl-0">
                            <UX
                                labelKey="questionone"
                                model="intialQuestionViewModel.lookForWorkIn"
                                radioStyle="radio"
                                type="radioGroup"
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Claims/PUA/PUAUnemploymentAssitanceInitialQuestions/#Index.root.jsx
BEFORE:
```jsx

                <UX type="row" className="form-section-spacing">
                    <UX type="column" className="col-md-12">
                        <UX
                            id="workatredhours"
                            labelKey="workatredhours"
                            ariaLabelText="I am still working but at reduced hours or pay"
                            model="claimDua.workReducedPayHoursIn"
                            radioStyle="radio"
                            type="radioGroup"
                            required
                            vertical-align="false"
                            className="dtmb-radio-horizontal"
```
AFTER (ADA compliant):
```jsx

                <UX type="row" className="form-section-spacing">
                    <UX type="column" className="col-md-12">
                        <UX
                            id="workatredhours"
                            labelKey="workatredhours"
                            model="claimDua.workReducedPayHoursIn"
                            radioStyle="radio"
                            type="radioGroup"
                            required
                            vertical-align="false"
                            className="dtmb-radio-horizontal"
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Claims/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx
        } else {
            this.fdrlpagination.pagination.options.hideSizePerPage = false;
            this.fdrlpagination.pagination.options.hidePageListOnlyOnePage = false;
        }
    };

    socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${row.title}`} className="hideCustomLabel">
            <UX
                type="radioButton"
                value={JSON.stringify(row)}></UX>
        </UX>
    );

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={Util.getLabelValue('employerlegalname') + ' ' + `${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"
               
            />
        );
    };

    employmentType = (index, row) => {
        switch (row.emprTypeCD) {
```
AFTER (ADA compliant):
```jsx
        } else {
            this.fdrlpagination.pagination.options.hideSizePerPage = false;
            this.fdrlpagination.pagination.options.hidePageListOnlyOnePage = false;
        }
    };

    socCD = (index, row) => {
        const rowId = row?.$id ?? index?.$id ?? index;
        const title = row?.title ?? '';

        return (
            <UX
                id={`jobtitle-radio_${rowId}`}
                type="radioButton"
                model="selectedRow"
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${title}`}
                value={JSON.stringify(row)}
            />
        );
    };

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={Util.getLabelValue('employerlegalname') + ' ' + `${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
        );
    };

    employmentType = (index, row) => {
        switch (row.emprTypeCD) {
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Workshare/EmployerCertification/SelectWorksharePlan/#index.root.jsx
BEFORE:
```jsx
        AppContext.model.setValue('totalcount', response.data.totalCount);
    }
    AppContext.model.setValue('showSpinner', false);
};


const formatDate = (_colData, rowData, index) => {
    return (
        <UX id={`date-${index}`} type="section" sectionType="span">
            {getDate(_colData, 'MM/DD/yyyy')}
        </UX>
    );
};

const selectedFileFormat = (rowData, index) => {
    return <UX radioStyle="radio" className="mt-0 mb-2 hideCustomLabel" type="radioGroup"
        change={() => {
            AppContext.model.setValue("selectedValue", index)
            AppContext.model.setValue("selectedRow", index.$id)
        }}
        model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${index.affGroupNA}`}>
        <UX id={`$id`} ariaLabelText="selecwrksplnheader" type="radioButton" value={index.$id}
        ></UX>
    </UX>
};

const contentLoader = async (type, data) => {
    try {

        if ((type === 'pagination' || type === 'sort')) {
```
AFTER (ADA compliant):
```jsx
        AppContext.model.setValue('totalcount', response.data.totalCount);
    }
    AppContext.model.setValue('showSpinner', false);
};



const createDateFormatter = (columnId) => (_colData, rowData, index) => {
    const uniqueId = rowData.$id || index;
    return (
        <UX id={`date-${columnId}-${uniqueId}`} type="section" sectionType="span">
            {getDate(_colData, 'MM/DD/yyyy')}
        </UX>
    );
};

const formatPlanCreateDate = createDateFormatter('planCreateDT');
const formatPlanStartDate = createDateFormatter('planEffBeginDT');
const formatPlanEndDate = createDateFormatter('planEffEndDT');

const selectedFileFormat = (rowData, index) => {
    return (
        <UX
            className="mt-0 mb-2"
            id={index.$id}
            ariaLabelText={Util.getLabelValue('selecwrksplnheader') + ' ' + index.workshareID}
            type="radioButton"
            change={() => {
                AppContext.model.setValue("selectedValue", index)
                AppContext.model.setValue("selectedRow", index.$id)
            }}
            model="selectedRow"
            value={index.$id} ></UX>
    )
};

const contentLoader = async (type, data) => {
    try {

        if ((type === 'pagination' || type === 'sort')) {
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/Claims/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx
        }
    };

    socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${row.title}`} className="hideCustomLabel">
            <UX
                id={`radio_${index.$id}`}
                type="radioButton"
                ariaLabelText={`radio_${index.$id}`}
                value={JSON.stringify(row)}></UX>
        </UX>
    );

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
```
AFTER (ADA compliant):
```jsx
        }
    };

    socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${row.title}`} className="hideCustomLabel">
            <UX
                type="radioButton"
                value={JSON.stringify(row)}></UX>
        </UX>
    );

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/NonMonetary/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/RedeterminationofCharges/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="bspdemprid"
                                    labelKey="bspdemprlbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ariaLabelText="bspdemprlbl"
                                    className="Updatelabelvalue hideCustomLabel"
                                    ref-table="YESNO"
                                    model="redetcharges.bspdEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="prevadjseplbl" type="label" labelKey="prevadjseplbl" />
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="bspdemprid"
                                    labelKey="bspdemprlbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ariaLabelText={Util.getLabelValue('bspdemprlbl')}
                                    className="Updatelabelvalue hideCustomLabel"
                                    ref-table="YESNO"
                                    model="redetcharges.bspdEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="prevadjseplbl" type="label" labelKey="prevadjseplbl" />
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/NonMonetary/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/RedeterminationofCharges/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="prevadjsepid"
                                    labelKey="prevadjseplbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ariaLabelText="prevadjseplbl"
                                    className="Updatelabelvalue hideCustomLabel"
                                    ref-table="YESNO"
                                    model="redetcharges.prvsAdjuSepIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="reworksatslbl" type="label" labelKey="reworksatslbl" />
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="prevadjsepid"
                                    labelKey="prevadjseplbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ariaLabelText={Util.getLabelValue('prevadjseplbl')}
                                    className="Updatelabelvalue hideCustomLabel"
                                    ref-table="YESNO"
                                    model="redetcharges.prvsAdjuSepIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="reworksatslbl" type="label" labelKey="reworksatslbl" />
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/NonMonetary/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/RedeterminationofCharges/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="reworksatsid"
                                    labelKey="reworksatslbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    className="Updatelabelvalue hideCustomLabel"
                                    ref-table="YESNO"
                                    model="redetcharges.reworkSatIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="rocissuedlbl" type="label" labelKey="rocissuedlbl" />
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="reworksatsid"
                                    labelKey="reworksatslbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ariaLabelText={Util.getLabelValue('reworksatslbl')}
                                    className="Updatelabelvalue hideCustomLabel"
                                    ref-table="YESNO"
                                    model="redetcharges.reworkSatIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="rocissuedlbl" type="label" labelKey="rocissuedlbl" />
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/NonMonetary/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/RedeterminationofCharges/Index.jsx
BEFORE:
```jsx
                                <UX
                                    id="rocissued"
                                    labelKey="rocissuedlbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    className="Updatelabelvalue hideCustomLabel"
                                    ref-table="YESNO"
                                    model="redetcharges.rocIssueIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="wageslbl" type="label" labelKey="wageslbl" />
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    id="rocissued"
                                    labelKey="rocissuedlbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    className="Updatelabelvalue hideCustomLabel"
                                    ariaLabelText={Util.getLabelValue('rocissuedlbl')}
                                    ref-table="YESNO"
                                    model="redetcharges.rocIssueIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="wageslbl" type="label" labelKey="wageslbl" />
                            </UX>
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/NonMonetary/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/RedeterminationofCharges/Index.jsx
BEFORE:
```jsx
                                <UX
                                    id="wages"
                                    labelKey="wageslbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    className="Updatelabelvalue hideCustomLabel"
                                    ref-table="YESNO"
                                    model="redetcharges.wagesBspdIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="mstrlbl" type="label" labelKey="mstrlbl" />
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    id="wages"
                                    labelKey="wageslbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    className="Updatelabelvalue hideCustomLabel"
                                    ariaLabelText={Util.getLabelValue('wageslbl')}
                                    ref-table="YESNO"
                                    model="redetcharges.wagesBspdIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="mstrlbl" type="label" labelKey="mstrlbl" />
                            </UX>
```

---

## ADA FIX (radioGroup) from app/src/Pages/Benefits/NonMonetary/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/RedeterminationofCharges/Index.jsx
BEFORE:
```jsx
                                <UX
                                    id="protesttimelyid"
                                    labelKey="protesttimelylbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    className="Updatelabelvalue hideCustomLabel"
                                    model="redetcharges.protestTimelyIn"></UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="column" className="col-12">
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    id="protesttimelyid"
                                    labelKey="protesttimelylbl"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    ariaLabelText={Util.getLabelValue('protesttimelylbl')}
                                    className="Updatelabelvalue hideCustomLabel"
                                    model="redetcharges.protestTimelyIn"></UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="column" className="col-12">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\ActivateExtAndDUA\ActivateExtDua.jsx
```jsx
<UX
                                    labelKey="staffrev"
                                    type="radioGroup"
                                    ariaLabelText="Staff Review Yes/No"
                                    required
                                    model="activateDua.program.staffReviewIn"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    labelSubstituteText={LabelErrors.translate('staffrev')}
                                    errormessages={{ required: 'common_mandatory_validation' }}>
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\CheckEnrollmentRequest\#index.root.jsx
```jsx
<UX
                                    id="options"
                                    labelKey="options"
                                    model="replacementPmtRqst.chekActionCode"
                                    radioStyle="radio"
                                    required
                                    labelSubstituteText={LabelErrors.translate('options')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    type="radioGroup"
                                    ref-table="PMT_ACT_CD"
                                    aria-labelledby="approvalHeading"
                                    aria-required="true">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\CheckEnrollmentRequest\#index.root.jsx
```jsx
<UX
                                    id="voidandreiisue"
                                    labelKey="voidandreiisue"
                                    required
                                    model="replacementPmtRqst.lostActionCode"
                                    radioStyle="radio"
                                    labelSubstituteText={LabelErrors.translate('voidandreiisue')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    type="radioGroup"
                                    ref-table="PMT_ACT_CD"
                                    aria-labelledby="approvalHeadingLost"
                                    aria-required="true">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\ExtensionProgram\ExtensionProgram.jsx
```jsx
<UX
                                    labelKey="wrkreq"
                                    required
                                    labelSubstituteText={LabelErrors.translate('wrkreq')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    type="radioGroup"
                                    ariaLabelText="wrkreq"
                                    model="programExt.program.workSrchIn"
                                    vertical-align="false"
                                    ref-table="YESNO">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\ExtensionProgram\ExtensionProgram.jsx
```jsx
<UX
                                    labelKey="ibiqchkreq"
                                    required
                                    labelSubstituteText={LabelErrors.translate('ibiqchkreq')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    type="radioGroup"
                                    ariaLabelText="ibiqchkreq"
                                    model="programExt.ibiqCheckIn"
                                    vertical-align="false"
                                    ref-table="YESNO">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                        labelKey="backdateindicatorlbl"
                                        model="ib4ResponseClaimantData.bckdtRsnIn"
                                        ariaLabelText={Util.getLabelValue('backdateindicatorlbl')}
                                        radioStyle="radio"
                                        type="radioGroup"
                                        name="backdateindicator"
                                        vertical-align="false"
                                        required
                                        change={onChangeBackdate}
                                        labelSubstituteText={LabelErrors.translate(
                                            'backdateindicatorlbl',
                                        )}
                                        errormessages={{ required: 'common_mandatory_validation' }}
                                        disabled={!AppContext.model.getValue('isResponseNew')}>
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                            labelKey="eligiblelbl"
                                            ariaLabelText={Util.getLabelValue('moneligibile')}
                                            model="ib4ResponseClaimantData.IB4DetailsData.MonEligibleIn"
                                            radioStyle="radio"
                                            type="radioGroup"
                                            vertical-align="false"
                                            name="moneligibile"
                                            required
                                            change={onChangeEligible}
                                            disabled={!AppContext.model.getValue('isResponseNew')}
                                            labelSubstituteText={LabelErrors.translate(
                                                'eligiblelbl',
                                            )}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                            labelKey="existingclaimlbl"
                                            ariaLabelText={Util.getLabelValue('existingclaimindic')}
                                            model="ib4ResponseClaimantData.IB4DetailsData.ExistingByeIn"
                                            radioStyle="radio"
                                            type="radioGroup"
                                            name="existingclaim"
                                            vertical-align="false"
                                            disabled={!AppContext.model.getValue('isResponseNew')}
                                            change={onChangeExistingCLaim}
                                            required
                                            labelSubstituteText={LabelErrors.translate(
                                                'existingclaimlbl',
                                            )}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                            labelKey="availablelbl"
                                            ariaLabelText={Util.getLabelValue('wagesindicator')}
                                            model="ib4ResponseClaimantData.IB4DetailsData.BalanceAvailIn"
                                            radioStyle="radio"
                                            type="radioGroup"
                                            name="wages"
                                            vertical-align="false"
                                            disabled={!AppContext.model.getValue('isResponseNew')}
                                            change={onChangeAvailable}
                                            required={
                                                AppContext.model.getValue(
                                                    'ib4ResponseClaimantData.IB4DetailsData.ExistingByeIn',
                                                ) === appConstants.yes
                                            }
                                            labelSubstituteText={LabelErrors.translate(
                                                'availablelbl',
                                            )}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                            id="maritimeVesselCountry"
                                            model="employerData.vesFrgnCntry"
                                            radioStyle="radio"
                                            type="radioGroup"
                                            ariaLabelText={Util.getLabelValue('maritimevessellbl')}
                                            labelKey="maritimevessellbl"
                                            vertical-align="false"
                                            disabled={!AppContext.model.getValue('isResponseNew')}
                                            labelSubstituteText={LabelErrors.translate(
                                                'maritimevessellbl',
                                            )}
                                            ref-table="YESNO">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                            id="ucfeSf8"
                                            model="employerData.ucfeSf8In"
                                            radioStyle="radio"
                                            type="radioGroup"
                                            labelKey="sf8lbl"
                                            ariaLabelText={Util.getLabelValue('sf8lbl')}
                                            disabled={!AppContext.model.getValue('isResponseNew')}
                                            vertical-align="false"
                                            labelSubstituteText={LabelErrors.translate('sf8lbl')}
                                            ref-table="YESNO">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                            id="ucfeFullTime"
                                            model="employerData.ucfeFullTimeIn"
                                            radioStyle="radio"
                                            type="radioGroup"
                                            labelKey="fulltimelbl"
                                            ariaLabelText={Util.getLabelValue('fulltimelbl')}
                                            disabled={!AppContext.model.getValue('isResponseNew')}
                                            vertical-align="false"
                                            labelSubstituteText={LabelErrors.translate(
                                                'fulltimelbl',
                                            )}
                                            ref-table="YESNO">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB5\#index.root.jsx
```jsx
<UX
                        id="radio"
                        labelKey="IB5DispositionHdr"
                        radioStyle="radio"
                        type="radioGroup"
                        vertical-align="true"
                        model="selectedRadioBtn"
                        className="hide-error radio-group-vertical"
                        required
                        ariaLabelText={Util.getLabelValue('IB5DispositionHdr')}
                        name="ib5ExceptionReasonGroup"
                        errormessages={{ required: 'common_mandatory_validation', }}>
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IB5Response\#index.root.jsx
```jsx
<UX
                                        model="ib5Response.radioData"
                                        radioStyle="radio"
                                        name="IB5Dispositionlbl"
                                        role="group"
                                        className="checkBoxGroupTextAlign"
                                        labelKey="IB5Dispositionlbl"
                                        type="radioGroup"
                                        labelSubstituteText={LabelErrors.translate('maritimeVesselCountry',)}
                                        errormessages={{
                                            required: 'common_mandatory_validation',
                                            NameValidator: 'maritimeVesselCountry',
                                        }}
                                        disabled={!AppContext.model.getValue('isNew')}
                                        vertical-align="true">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\IBIQSearch\IBIQSearch.jsx
```jsx
<UX
                    labelKey={`rowClick_${index}`}
                    radioStyle="radio"
                    ariaLabelText="ariaSelect"
                    model="selectedStateSearch"
                    type="radioGroup"
                    className="radio-group"
                >
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\UCFE\#index.root.jsx
```jsx
<UX
                            id="ucfeExceptionResolution"
                            name="ucfeExceptionResolution"
                            labelKey="selectoptionlbl"
                            required
                            errormessages={{ required: 'common_mandatory_validation' }}
                            labelSubstituteText={LabelErrors.translate(
                                'selectoptionlbl',
                            )}
                            model="ucfeResolution"
                            radioStyle="radio"
                            vertical-align="false"
                            role="radiogroup"
                            ariaLabelText={Util.getLabelValue('selectoptionlbl')}
                            type="radioGroup">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\Workflows\NewEmploymentVerificationRequirement\#index.root.jsx
```jsx
<UX
                            model="Conformation"
                            radioStyle="radio"
                            type="radioGroup"
                            ariaLabelText={Util.getLabelValue('selectanoption')}
                            labelKey="selectanoption"
                            name="selectanoption"
                            vertical-align="false"
                            click
                            change={handleRadioChange}
                            className="spaced-radio-group hideCustomLabel">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetition\#index.root.jsx
```jsx
<UX
                        model="isSelectEmp"
                        radioStyle="radio"
                        type="radioGroup"
                        name="sateandnonstateemployer"
                        labelKey="selectOptionlbl"
                        ariaLabelText={Util.getLabelValue('selectOptionlbl')}
                        className="hideCustomLabel mt-0"
                        click
                        vertical-align="false">
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\TRAContinuedClaim\TRAAbleAndAvailableIssue\#index.root.jsx
```jsx
<UX
                                labelKey="abletowork"
                                className="dtmb-instructional-text bold-text"
                                type="radioGroup"
                                radioStyle="radio"
                                required={
                                    AppContext.model.getValue('cquestionsViewModel.ableIn') ===
                                    appConstants.no
                                }
                                showIf={
                                    AppContext.model.getValue('cquestionsViewModel.ableIn') ===
                                    appConstants.no
                                }
                                model="cquestionsViewModel.ableRsnCD"
                                aria-describedby="ableAndAvailableIssue"
                                vertical-align="true"
                                labelSubstituteText={LabelErrors.translate('abletowork')}
                                errormessages={{ required: 'common_mandatory_validation' }}>
```

---

## ADA COMPLIANT PATTERN (radioGroup) from app\src\Pages\TRAContinuedClaim\TRAAbleAndAvailableIssue\#index.root.jsx
```jsx
<UX
                                labelKey="ableAndAvailableIssuesLbl"
                                className="dtmb-instructional-text bold-text"
                                type="radioGroup"
                                radioStyle="radio"
                                required={
                                    AppContext.model.getValue('cquestionsViewModel.avlIn') ===
                                    appConstants.no
                                }
                                showIf={
                                    AppContext.model.getValue('cquestionsViewModel.avlIn') ===
                                    appConstants.no
                                }
                                model="cquestionsViewModel.avlRsnCD"
                                aria-describedby="ableAndAvailableIssue"
                                vertical-align="true"
                                labelSubstituteText={LabelErrors.translate(
                                    'ableAndAvailableIssuesLbl',
                                )}
                                errormessages={{ required: 'common_mandatory_validation' }}>
```