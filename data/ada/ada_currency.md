# ADA examples for Lift <UX type="currency">

---

## ADA FIX (currency) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/SelectRationale/SelectRationale.jsx
BEFORE:
```jsx
                hidePageListOnlyOnePage: false,
                pageButtonRenderer: pageButtonRenderer,
                sizePerPageRenderer: sizePerPageRenderer,
            },
        },
    };
    formatAmount = (col, row, index, text) => {
        const earningWeekIndex = this.getEarningWeekIndex(row);
        if (earningWeekIndex < 0) {
            return null;
        }
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                maxLength={7}
                decimals={2}
                maxValue="99999.99"
                usePrefixStyle="prepend"
                id={`earnAmt_${earningWeekIndex}`}
                model={`rationaleDetails.earningWeeks[${earningWeekIndex}].earnAm`}
                className="textBoxWidth-datatable"
                errormessages={{ required: 'amountError' }}
                labelSubstituteText={labelErrors.translate('amountError')}
                ariaLabelText={`Amount, Week Ending ` + shortDate(getDate(addDate(row.wkBeginDT, 6)))}
            ></UX>
        );
    };

    getFrom = (col, row, index, text) => {
        if (row !== undefined) {
            return shortDate(row.wkBeginDT, 6);
        }
    };
```
AFTER (ADA compliant):
```jsx
                hidePageListOnlyOnePage: false,
                pageButtonRenderer: pageButtonRenderer,
                sizePerPageRenderer: sizePerPageRenderer,
            },
        },
    };

    getFrom = (col, row, index, text) => {
        if (row !== undefined) {
            return shortDate(row.wkBeginDT, 6);
        }
    };
```

---

## ADA FIX (currency) from app/src/Pages/OutsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const qtr3Col = (colData, rowData, index) => {
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                labelKey="qtrheadercolname1"
                ariaLabelText={
                    (AppContext.model.getValue('qtrheadercolname1') || '') +
                    ' ' +
                    Util.getLabelValue('wages')
                }
                usePrefixStyle="prepend"
                id={`qtr3_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr3Wages`}
```
AFTER (ADA compliant):
```jsx
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
        );
    };
 
    const qtr3Col = (colData, rowData, index) => {
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                labelKey="qtrheadercolname1"
                usePrefixStyle="prepend"
                id={`qtr3_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr3Wages`}
```

---

## ADA FIX (currency) from app/src/Pages/OutsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const qtr4Col = (colData, rowData, index) => {
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                labelKey="qtrheadercolname0"
                ariaLabelText={
                    (AppContext.model.getValue('qtrheadercolname0') || '') +
                    ' ' +
                    Util.getLabelValue('wages')
                }
                usePrefixStyle="prepend"
                id={`qtr4_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr4Wages`}
```
AFTER (ADA compliant):
```jsx
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
        );
    };
 
    const qtr4Col = (colData, rowData, index) => {
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                labelKey="qtrheadercolname0"
                usePrefixStyle="prepend"
                id={`qtr4_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr4Wages`}
```

---

## ADA FIX (currency) from app/src/Pages/OutsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
    const qtr3Col = (colData, rowData, index) => {
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                ariaLabelText={Util.getLabelValue("wages")}
                usePrefixStyle="prepend"
                id={`qtr3_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr3Wages`}
```
AFTER (ADA compliant):
```jsx
    const qtr3Col = (colData, rowData, index) => {
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                labelKey="qtrheadercolname1"
                ariaLabelText={
                    (AppContext.model.getValue('qtrheadercolname1') || '') +
                    ' ' +
                    Util.getLabelValue('wages')
                }
                usePrefixStyle="prepend"
                id={`qtr3_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr3Wages`}
```

---

## ADA FIX (currency) from app/src/Pages/OutsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
    const qtr4Col = (colData, rowData, index) => {
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                ariaLabelText={Util.getLabelValue("wages")}
                usePrefixStyle="prepend"
                id={`qtr4_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr4Wages`}
```
AFTER (ADA compliant):
```jsx
    const qtr4Col = (colData, rowData, index) => {
        return (
            <UX
                prefixLabelText="$"
                separator=","
                type="currency"
                labelKey="qtrheadercolname0"
                ariaLabelText={
                    (AppContext.model.getValue('qtrheadercolname0') || '') +
                    ' ' +
                    Util.getLabelValue('wages')
                }
                usePrefixStyle="prepend"
                id={`qtr4_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr4Wages`}
```

---

## ADA FIX (currency) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-3 text-left">
                                <UX
                                    id="grossamtlbl"
                                    type="currency"
                                    labelKey="grossamtlbl"
                                    className="hideCustomLabel"
                                    ariaLabelText={Util.getLabelValue('grossamtlbl')}
                                    model="earnings.protestEmprAmt"
                                    prefixLabelText="$"
                                    inputMode="decimal"
                                    decimals={2}
                                    fixedDecimalScale={2}
                                    usePrefixStyle="prepend"
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-3 text-left">
                                <UX
                                    id="grossamtlbl"
                                    type="currency"
                                    labelKey="grossamtlbl"
                                    className="hideCustomLabel"
                                    model="earnings.protestEmprAmt"
                                    prefixLabelText="$"
                                    inputMode="decimal"
                                    decimals={2}
                                    fixedDecimalScale={2}
                                    usePrefixStyle="prepend"
```

---

## ADA FIX (currency) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-3 text-left">
                                <UX
                                    id="weekbnftchrglbl"
                                    type="currency"
                                    labelKey="weekbnftchrglbl"
                                    className="hideCustomLabel"
                                    ariaLabelText={Util.getLabelValue('weekbnftchrglbl')}
                                    model="earnings.emprWeekBnftChrgAmt"
                                    prefixLabelText="$"
                                    inputMode="decimal"
                                    decimals={2}
                                    fixedDecimalScale={2}
                                    usePrefixStyle="prepend"
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-3 text-left">
                                <UX
                                    id="weekbnftchrglbl"
                                    type="currency"
                                    labelKey="weekbnftchrglbl"
                                    className="hideCustomLabel"
                                    model="earnings.emprWeekBnftChrgAmt"
                                    prefixLabelText="$"
                                    inputMode="decimal"
                                    decimals={2}
                                    fixedDecimalScale={2}
                                    usePrefixStyle="prepend"
```

---

## ADA FIX (currency) from app/src/Pages/ManageRepayments/ApplyRedistribute/#index.root.jsx
BEFORE:
```jsx
        <UX
            prefixLabelText="$"
            separator=","
            type="currency"
            usePrefixStyle="prepend"
            id={`editRdstbAmt${rowData.$id}`}
            className="textBoxWidth-datatable"
            maxLength="12"
            inputMode="decimal"
            decimals={2}
            fixedDecimalScale={2}
            maxValue="99999.00"
            allowNegative={false}
            ariaLabelText={Util.getLabelValue('rdstbam')}
            model={`applyRedistributionDetails[${index}].rdstbAmt`}></UX>
    );

    const FormatAmount = (param) => {
        return (
            <UX type="section" sectionType="span" className="mb-0">
```
AFTER (ADA compliant):
```jsx
        <UX
            prefixLabelText="$"
            separator=","
            type="currency"
            usePrefixStyle="prepend"
            id={`editRdstbAmt${rowData.$id}`}
            className="textBoxWidth-datatable hideCustomLabel"
            labelKey="rdstbam"
            maxLength="12"
            inputMode="decimal"
            decimals={2}
            fixedDecimalScale={2}
            maxValue="99999.00"
            allowNegative={false}
            model={`applyRedistributionDetails[${index}].rdstbAmt`}></UX>
    );

    const FormatAmount = (param) => {
        return (
            <UX type="section" sectionType="span" className="mb-0">
```

---

## ADA FIX (currency) from app/src/Pages/DUA/AnnualIncomeInformation/#index.root.jsx
BEFORE:
```jsx
                            separator=","
                            inputMode="decimal"
                            decimals={2}
                            maxValue="99999999.00"
                            fixedDecimalScale={2}
                            type="currency"
                            labelKey="question2"
                            // ariaLabelText={Util.getLabelValue('ques2currencyaria')}
                            model="annualIncomeInfoViewModel.bizAm"></UX>
                    </UX>
                    <UX type="column" className="col-12 col-md-3 p-2">
                        <UX
                            defaultOption="true"
                            className="duawidthresp hideCustomLabel"
```
AFTER (ADA compliant):
```jsx
                            separator=","
                            inputMode="decimal"
                            decimals={2}
                            maxValue="99999999.00"
                            fixedDecimalScale={2}
                            type="currency"
                            model="annualIncomeInfoViewModel.bizAm"></UX>
                    </UX>
                    <UX type="column" className="col-12 col-md-3 p-2">
                        <UX
                            defaultOption="true"
                            className="duawidthresp hideCustomLabel"
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\ExtensionProgram\ExtensionProgram.jsx
```jsx
<UX
                                            disabled={
                                                AppContext.model.getValue('programExt.updateOprtn') ||
                                                AppContext.model.getValue('EditFlag')
                                            }
                                            prefixLabelText="$"
                                            separator=","
                                            labelKey="highQtrInput"
                                            className="hideCustomLabel"
                                            type="currency"
                                            ariaLabelText={Util.getLabelValue('highQtrInput')}
                                            maxLength="3"
                                            inputMode="decimal"
                                            decimals={2}
                                            model="programExt.bpHqwNU">
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\IB14Request\#index.root.jsx
```jsx
<UX
                    id={`employerName-${index}`}
                    model={`employerData.quarterWages[${index}].wages`}
                    prefixLabelText="$"
                    separator=","
                    type="currency"
                    maxLength="10"
                    decimals={2}
                    tabIndex={0}
                    ariaLabelText={`${Util.getLabelValue('employerwageslbl')} ${qtr}`}
                    fixedDecimalScale={2}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                        id={`employerName-${originalIndex}`}
                        model={`employerData.quarterWages[${originalIndex}].wages`}
                        prefixLabelText="$"
                        separator=","
                        type="currency"
                        disabled={
                            !AppContext.model.getValue('isResponseNew') &&
                            !AppContext.model.getValue('isPayingState')
                        }
                        maxLength="20"
                        ariaLabelText={`${Util.getLabelValue('employerwageslbl')} ${qtr}`}
                        decimals={2}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\IB4Response\#index.root.jsx
```jsx
<UX
                                            id="mba"
                                            model="ib4ResponseClaimantData.IB4DetailsData.MbaAm"
                                            type="currency"
                                            inputMode="currency"
                                            labelKey="mbalbl"
                                            maxLength="8"
                                            prefixLabelText="$"
                                            separator=","
                                            decimals={2}
                                            ariaLabelText={Util.getLabelValue('maxbenamt')}
                                            required={
                                                AppContext.model.getValue(
                                                    'ib4ResponseClaimantData.IB4DetailsData.MonEligibleIn',
                                                ) === appConstants.yes
                                            }
                                            disabled={!AppContext.model.getValue('isResponseNew')}
                                            labelSubstituteText={LabelErrors.translate('mbalbl')}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}
                                        />
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\IB6StateSummaryAndDetails\#index.root.jsx
```jsx
<UX
                        type="currency"
                        prefixLabelText="$"
                        model={`ib6Hdr.iB6DtlViewModels[${index}].actualPaidAm`}
                        id={`paidAmtInput-${index}`}
                        separator=","
                        inputMode="decimal"
                        required
                        showIf={isAddNew}
                        autoFocus={isAddNew}
                        disabled={isDisabled}
                        usePrefixStyle="prepend"
                        decimals={2}
                        fixedDecimalScale={2}
                        maxValue="99999.00"
                        minValue="-99999.00"
                        maxLength="5"
                        ariaLabelledText="paidAmtInput_label helptext"
                        placeholder="$0.00"
                        labelSubstituteText={LabelErrors.translate('creditamtlbl')}
                        errormessages={{ required: 'common_mandatory_validation' }}
                    />
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\OutsideClaimInquiry\#index.root.jsx
```jsx
<UX
                prefixLabelText="$"
                separator=","
                type="currency"
                usePrefixStyle="prepend"
                id={`qtr1_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                allowNegative="{false}"
                ariaLabelText="3rd Qtr 2025"
                labelKey="qtrheadercolname3"
                model={`wageInformation[${rowData.$id - 1}].qtr1Wages`}
                className="hideCustomLabel currency-cell width120px"
                validationRules={'NegativeNumberValidator'}
                errormessages={{
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
            />
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\OutsideClaimInquiry\#index.root.jsx
```jsx
<UX
                prefixLabelText="$"
                separator=","
                type="currency"
                usePrefixStyle="prepend"
                labelKey="qtrheadercolname2"
                id={`qtr2_${rowData.$id}`}
                maxLength="10"
                ariaLabelText="2nd Qtr 2025"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr2Wages`}
                className="hideCustomLabel currency-cell width120px"
                validationRules={'NegativeNumberValidator'}
                errormessages={{
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\OutsideClaimInquiry\#index.root.jsx
```jsx
<UX
                prefixLabelText="$"
                separator=","
                type="currency"
                labelKey="qtrheadercolname1"
                usePrefixStyle="prepend"
                id={`qtr3_${rowData.$id}`}
                maxLength="10"
                ariaLabelText="1st Qtr 2025"
                minValue="0"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr3Wages`}
                className="hideCustomLabel currency-cell width120px"
                validationRules={'NegativeNumberValidator'}
                errormessages={{
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\OutsideClaimInquiry\#index.root.jsx
```jsx
<UX
                prefixLabelText="$"
                separator=","
                type="currency"
                labelKey="qtrheadercolname0"
                usePrefixStyle="prepend"
                id={`qtr4_${rowData.$id}`}
                maxLength="10"
                minValue="0"
                ariaLabelText="4th Qtr 2025"
                allowNegative="{false}"
                model={`wageInformation[${rowData.$id - 1}].qtr4Wages`}
                className="hideCustomLabel currency-cell width120px"
                validationRules={'NegativeNumberValidator'}
                errormessages={{
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\PenaltyDetail\#index.root.jsx
```jsx
<UX
                                prefixLabelText="$"
                                separator=","
                                type="currency"
                                ariaLabelText="pamt"
                                model="overPaymentPenaltie.unpaidAm"
                                required
                                className="ux-col-md-6 pl-0 hideRequiredLabel text-left m-auto font-size-16"
                                inputMode="decimal"
                                decimals={2}
                                usePrefixStyle="prepend"
                                fixedDecimalScale={2}
                                maxLength="12"
                                maxValue="99999.00"
                                showIf={!AppContext.model.getValue('isEdit')}
                                errormessages={{
                                    required: 'penaltyamtreq',
                                }}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\RTAA\AddReEmployment\#index.root.jsx
```jsx
<UX
                            labelKey="RegHrRte"
                            disabled={
                                AppContext.model.getValue('claimantRTAAflag') &&
                                Lift.Application.Security.getProfile().userTP ===
                                Lift.Application.AppConstants.claimant
                            }
                            id="RegHrRte"
                            model="rTAAEmploymentDetailViewModel.regHRRate"
                            required
                            aria-required="true"
                            decimals={2}
                            prefixLabelText="$"
                            separator=","
                            maxValue="99999.99"
                            maxLength="5"
                            validationRules={'RateOfPayValidation'}
                            errormessages={{
                                required: 'common_mandatory_validation',
                                RateOfPayValidation: 'RateOfPayError',
                            }}
                            usePrefixStyle="prepend"
                            type="currency"
                            labelSubstituteText={labelErrors.translate('RegHrRte')}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\WageDetail\AdjustWages\AdjustWages.jsx
```jsx
<UX
                        prefixLabelText="$"
                        separator=","
                        type="currency" ariaLabelText="Ui gross wages"
                        usePrefixStyle="prepend"
                        maxValue="999999999.99"
                        id={`EditGrossWageone${rowData.recNU - 1}`}
                        aria-labelledby="grosswages"
                        className="textBoxWidth-datatable hide-required-label"
                        allowNegative={false}
                        required={wageVisaDtl === 'N' || wageVisaDtl === undefined}
                        change={(e) => { this.grossUdtDt(e, colData, rowData, rowData.recNU - 1); this.setIsAdjustedProperty(colData, rowData, rowData.recNU - 1) }}
                        labelSubstituteText={labelErrors.translate('grosswageslabel')}
                        errormessages={{ 'required': 'mandatory_grosswages_validation', maxLengthValidation: 'maxLengthErrorMsg' }}
                        validationRules={'maxLengthValidation:' + 20}
                        disabled={
                            AppContext.model.getValue('WageDetailViewModel.isAuditAvailable') === true
                        }
                        decimals={2}
                        model={`WageDetailViewModel.wageTempDataDetails[${rowData.recNU - 1}].grossWages`}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\WageDetail\AdjustWages\AdjustWages.jsx
```jsx
<UX
            prefixLabelText="$"
            separator=","
            type="currency"
            usePrefixStyle="prepend" ariaLabelText="Ui gross wages"
            id={`EditGrossWagesObj${index}`}
            className="textBoxWidth-datatable"
            decimals={2}
            errormessages={{ maxLengthValidation: 'maxLengthErrorMsg' }}
            validationRules={'maxLengthValidation:' + 20}
            model={`WageDetailViewModel.wageTempDataDetails[${index}].obligationGrossWages`}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\WageDetail\AdjustWages\AdjustWages.jsx
```jsx
<UX
                    prefixLabelText="$"
                    separator=","
                    type="currency"
                    usePrefixStyle="prepend"
                    id={`EditGrossWagetwo${rowData.recNU - 1}`}
                    maxValue="999999999.99"
                    aria-labelledby="grosswages"
                    allowNegative={false}
                    className="textBoxWidth-datatable hide-required-label"
                    disabled={wageVisaDetail === Lift.Application.AppConstants.no || wageVisaDetail === undefined}
                    labelSubstituteText={labelErrors.translate('obligationtaxgrosswagelbl')}
                    required={wageVisaDetail === 'Y'}
                    errormessages={{ 'required': 'common_mandatory_validation', maxLengthValidation: 'maxLengthErrorMsg' }}
                    decimals={2}
                    validationRules={'maxLengthValidation:' + 20}
                    model={`WageDetailViewModel.wageTempDataDetails[${rowData.recNU - 1}].obligationGrossWages`}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\WageDetail\SubmitWages\SubmitWages.jsx
```jsx
<UX
                    prefixLabelText="$"
                    separator=","
                    type="currency"
                    usePrefixStyle="prepend"
                    maxValue="999999999.99"
                    id={`EditGrossWagetwo${rowData.recNU - 1}`}
                    aria-labelledby="grosswages"
                    allowNegative={false}
                    className="textBoxWidth-datatable hide-required-label"
                    disabled={wageVisaDetail === Lift.Application.AppConstants.no || wageVisaDetail === undefined}
                    labelSubstituteText={labelErrors.translate('obligationtaxgrosswagelbl')}
                    required={wageVisaDetail === 'Y'}
                    validationRules={'maxLengthValidation:' + 20}
                    errormessages={{ 'required': 'common_mandatory_validation', maxLengthValidation: 'maxLengthErrorMsg' }}
                    decimals={2}
                    model={`WageDetailViewModel.wageTempDataDetails[${rowData.recNU - 1}].obligationGrossWages`}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\WageDetail\SubmitWages\SubmitWages.jsx
```jsx
<UX
                        prefixLabelText="$"
                        separator=","
                        type="currency" ariaLabelText="Ui gross wages"
                        usePrefixStyle="prepend"
                        id={`EditGrossWageone${rowData.recNU - 1}`}
                        aria-labelledby="grosswages"
                        maxValue="999999999.99"
                        className="textBoxWidth-datatable hide-required-label"
                        allowNegative={false}
                        required={wageVisaDtl === 'N' || wageVisaDtl === undefined}
                        change={(e) => this.grossUdtDt(e, colData, rowData, rowData.recNU - 1)}
                        labelSubstituteText={labelErrors.translate('grosswageslabel')}
                        errormessages={{ 'required': 'mandatory_grosswages_validation', maxLengthValidation: 'maxLengthErrorMsg' }}
                        validationRules={'maxLengthValidation:' + 20}
                        decimals="2"
                        model={`WageDetailViewModel.wageTempDataDetails[${rowData.recNU - 1}].grossWages`}
                    >
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\Payments\ViewPayment\NineFourtySearchResults\#Index.root.jsx
```jsx
<UX
                    prefixLabelText="$"
                    separator=","
                    type="currency"
                    decimals="2"
                    usePrefixStyle="prepend"
                    aria-labelledby="grosswages"
                    className="textBoxWidth-datatable text-nowrap"
                    disabled={!rowData.isEditabletbl}
                    errormessages={{ maxLengthValidation: 'maxLengthErrorMsg' }}
                    validationRules={'maxLengthValidation:' + 14}
                    model={`searchresultdatatable[${rowData.$id - AppContext.model.getValue('searchresultdatatable[0].$id')}].taxesPaidAfterFeb10`}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\Payments\ViewPayment\NineFourtySearchResults\#Index.root.jsx
```jsx
<UX
                    prefixLabelText="$"
                    separator=","
                    type="currency"
                    decimals="2"
                    usePrefixStyle="prepend"
                    aria-labelledby="grosswages"
                    className="textBoxWidth-datatable text-nowrap"
                    disabled={!rowData.isEditabletbl}
                    errormessages={{ maxLengthValidation: 'maxLengthErrorMsg' }}
                    validationRules={'maxLengthValidation:' + 14}
                    model={`searchresultdatatable[${rowData.$id - AppContext.model.getValue('searchresultdatatable[0].$id')}].taxesPaidFeb1ToFeb10`}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\Payments\ViewPayment\NineFourtySearchResults\#Index.root.jsx
```jsx
<UX
                    prefixLabelText="$"
                    separator=","
                    type="currency"
                    decimals="2"
                    usePrefixStyle="prepend"
                    aria-labelledby="grosswages"
                    className="textBoxWidth-datatable text-nowrap"
                    disabled={!rowData.isEditabletbl}
                    errormessages={{ maxLengthValidation: 'maxLengthErrorMsg' }}
                    validationRules={'maxLengthValidation:' + 14}
                    model={`searchresultdatatable[${rowData.$id - AppContext.model.getValue('searchresultdatatable[0].$id')}].taxesPaidToFeb1`}>
```

---

## ADA COMPLIANT PATTERN (currency) from app\src\Pages\Revenue\Payments\ViewPayment\NineFourtySearchResults\#Index.root.jsx
```jsx
<UX
                    prefixLabelText="$"
                    separator=","
                    type="currency"
                    decimals="2"
                    usePrefixStyle="prepend"
                    aria-labelledby="grosswages"
                    className="textBoxWidth-datatable text-nowrap"
                    disabled={!rowData.isEditabletbl}
                    errormessages={{ maxLengthValidation: 'maxLengthErrorMsg' }}
                    validationRules={'maxLengthValidation:' + 14}
                    model={`searchresultdatatable[${rowData.$id - AppContext.model.getValue('searchresultdatatable[0].$id')}].stateTaxableWages`}>
```