# ADA examples for Lift <UX type="buttonGroup">

---

## ADA FIX (buttonGroup) from app/src/Pages/MultiClaimantIssueDetails/MultiClaimantAsscEmpClaimants/#index.root.jsx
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

## ADA FIX (buttonGroup) from app/src/Pages/Revenue/Workflow/WageAdjustmentException/WageAdjustmentApproveDenial/#Index.root.jsx
BEFORE:
```jsx
                                            appConstants.Pending, appConstants.inprogress
                                        ].includes(
                                            AppContext.model.getValue('rowData.StatusCd')
                                        )
                                        || secureComp
                                    }
                                    aria-required=""
                                    showRemaining
                                    maxLength="250"
                                ></UX>
                            </UX>
                        </UX>


                    </UX>
                </UX>
                <UX type="row" className="col-12 px-0">
                    <UX type="column" className="px-0">
                        <UX groupAlign="right" type="buttonGroup">
                            <UX
```
AFTER (ADA compliant):
```jsx
                                            appConstants.Pending, appConstants.inprogress
                                        ].includes(
                                            AppContext.model.getValue('rowData.StatusCd')
                                        )
                                        || secureComp
                                    }
// eslint-disable-next-line jsx-a11y/aria-proptypes
                                    aria-required=""
                                    showRemaining
                                    maxLength="250"
                                ></UX>
                            </UX>
                        </UX>

                    </UX>
                </UX>
                <UX type="row" className="col-12 px-0">
                    <UX type="column" className="px-0">
                        <UX groupAlign="right" type="buttonGroup">
                            <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/IB6PaperBillDataEntry/#index.root.jsx
BEFORE:
```jsx
                </UX>
                <UX
                    type="modal"
                    isOpen={AppContext.model.getValue('showDeleteConfirmation')}
                    requestClose={cancelDeleteIB6DataEntry}
                    ariaLabelledBy="ib6-delete-confirmation-title"
                >
                    <UX type="section" className="p-3">
                        <UX
                            id="ib6-delete-confirmation-title"
                            type="header"
                            header-size="2"
                            labelKey="confirm"
                        />
                        <UX
                            id="ib6-delete-confirmation-message"
                            type="para"
                            aria-live="assertive"
                            aria-atomic="true"
                        >
                            {Util.getLabelValue('ib6DeleteConfirmationMessage')}
                        </UX>
                        <UX groupAlign="center" type="buttonGroup">
                            <UX
                                id="confirm-delete"
```
AFTER (ADA compliant):
```jsx
                </UX>
                <UX
                    type="modal"
                    isOpen={AppContext.model.getValue('showDeleteConfirmation')}
                    requestClose={cancelDeleteIB6DataEntry}
                    ariaLabelledBy="ib6-delete-confirmation-title"
                    ariaDescribedby="ib6-delete-confirmation-message"
                    onAfterOpen={handleDeleteConfirmationAfterOpen}
                    onAfterClose={focusDeleteButton}
                    shouldReturnFocusAfterClose={false}
                >
                    <UX type="section" className="p-3">
                        <UX
                            id="ib6-delete-confirmation-title"
                            type="header"
                            header-size="1"
                            labelKey="confirm"
                        />
                        <UX
                            id="ib6-delete-confirmation-message"
                            type="para"
                        >
                            {Util.getLabelValue('ib6DeleteConfirmationMessage')}
                        </UX>
                        <UX groupAlign="center" type="buttonGroup">
                            <UX
                                id="confirm-delete"
```

---

## ADA FIX (buttonGroup) from app/src/Pages/ViewAndMaintain/TRA/PetitionSearch/#index.root.jsx
BEFORE:
```jsx
                                        falseValue={false}></UX>
                                    <UX
                                        linkWith="contains"
                                        position="top"
                                        type="tooltip"
                                        labelKey="containsTooltip"
                                        ariaLabel={AppContext.model.getValue('containslbl') + ' ' + AppContext.model.getValue('tooltiplbl') + ' ' + Util.getLabelValue('containsTooltip') }
                                        tooltipIcon="fa fa-info-circle mt-1"></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="button-group-right-aligned button-group-equal-width">
                            <UX groupAlign="right" type="buttonGroup">
```
AFTER (ADA compliant):
```jsx
                                        falseValue={false}></UX>
                                    <UX
                                        linkWith="contains"
                                        position="top"
                                        type="tooltip"
                                        labelKey="containsTooltip"
                                        ariaLabel={AppContext.model.getValue('containslbl') + ' ' + AppContext.model.getValue('tooltiplbl') + ' ' + Util.getLabelValue('containsTooltip')}
                                        tooltipIcon="fa fa-info-circle mt-1"></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="button-group-right-aligned button-group-equal-width">
                            <UX groupAlign="right" type="buttonGroup">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/UCXDetailsResponse/#index.root.jsx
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

## ADA FIX (buttonGroup) from app/src/Pages/UCXandUCFETransactionSearch/#index.root.jsx
BEFORE:
```jsx
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="searchassertivelbl"
                                    ariaLabel={Util.getLabelValue('ucxucfetransctionlbl') + ' ' + Util.getLabelValue('tooltip')}
                                />
                            </UX>
                        </UX>
                        <UX type="para" className="sr-only" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="row" className="ux-row-center">
                            <UX groupAlign="center" type="buttonGroup">
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="searchassertivelbl"
                                    ariaLabel={Util.getLabelValue('ucxucfetransctionlbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('searchassertivelbl')}
                                />
                            </UX>
                        </UX>
                        <UX type="para" className="sr-only" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="row" className="ux-row-center">
                            <UX groupAlign="center" type="buttonGroup">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/BenefitModule/TransactionSearch/#index.root.jsx
BEFORE:
```jsx
                                    labelSubstituteText={labelErrors.translate('cwctransctionlbl')}></UX>
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    ariaLabel={AppContext.model.getValue(
                                        'transactionlbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('searchassertivelbl')}
                                    labelKey="searchassertivelbl"
                                />
                            </UX>
                            <UX type="lineBreak"></UX>
                            <UX type="row" className="ux-row-center">
                                <UX groupAlign="center" type="buttonGroup">
```
AFTER (ADA compliant):
```jsx
                                    labelSubstituteText={labelErrors.translate('cwctransctionlbl')}></UX>
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    ariaLabel={AppContext.model.getValue('transactionlbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('searchassertivelbl')}
                                    labelKey="searchassertivelbl"
                                />
                            </UX>
                            <UX type="lineBreak"></UX>
                            <UX type="row" className="ux-row-center">
                                <UX groupAlign="center" type="buttonGroup">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/ProtestMonetary/MonetaryProtestAcknowledgement/#index.root.jsx
BEFORE:
```jsx
                            <UX id="protestAcklbl2id" type="para" labelKey="protestAcklbl2"></UX>
                            <UX
                                linkWith="protestAcklbl2id"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('protestAcklbl2') + ' ' + Util.getLabelValue('tooltip')}
                                labelKey="printConfirmationTooltiplbl">
                            </UX>
                        </UX>
                        <UX type="row">
                            <UX groupAlign="center" type="buttonGroup">
                                <UX
```
AFTER (ADA compliant):
```jsx
                            <UX id="protestAcklbl2id" type="para" labelKey="protestAcklbl2"></UX>
                            <UX
                                linkWith="protestAcklbl2id"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('protestAcklbl2') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('printConfirmationTooltiplbl')}
                                labelKey="printConfirmationTooltiplbl">
                            </UX>
                        </UX>
                        <UX type="row">
                            <UX groupAlign="center" type="buttonGroup">
                                <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Extensions/MaintainContactInformation/ContactInfoModal/ContactInfo.jsx
BEFORE:
```jsx
                                falseValue="N"></UX>
                        </UX>
                        <UX
                            linkWith="electroniccoresspondance"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('electroniccoresspondancelbl') + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="electroniccoresspondancetooltip"></UX>
                    </UX>
                    <UX type="row">
                        <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                            <UX
```
AFTER (ADA compliant):
```jsx
                                falseValue="N"></UX>
                        </UX>
                        <UX
                            linkWith="electroniccoresspondance"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('electroniccoresspondancelbl') + Util.getLabelValue('tooltip') + Util.getLabelValue('electroniccoresspondancetooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="electroniccoresspondancetooltip"></UX>
                    </UX>
                    <UX type="row">
                        <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                            <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/ViewAndMaintain/TRA/PetitionSearch/#index.root.jsx
BEFORE:
```jsx
                                        trueValue={true}
                                        falseValue={false}></UX>
                                    <UX
                                        linkWith="contains"
                                        position="top"
                                        type="tooltip"
                                        tooltipIcon="fa fa-info-circle mt-1"
                                        labelKey="containsTooltip"
                                        ariaLabel={AppContext.model.getValue('containslbl') + ' ' + AppContext.model.getValue('tooltiplbl')}></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="button-group-right-aligned button-group-equal-width">
                            <UX groupAlign="right" type="buttonGroup">
                                <UX
```
AFTER (ADA compliant):
```jsx
                                        trueValue={true}
                                        falseValue={false}></UX>
                                    <UX
                                        linkWith="contains"
                                        position="top"
                                        type="tooltip"
                                        labelKey="containsTooltip"
                                        ariaLabel={AppContext.model.getValue('containslbl') + ' ' + AppContext.model.getValue('tooltiplbl') + ' ' + Util.getLabelValue('containsTooltip') }
                                        tooltipIcon="fa fa-info-circle mt-1"></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="button-group-right-aligned button-group-equal-width">
                            <UX groupAlign="right" type="buttonGroup">
                                <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Extensions/MaintainContactInformation/ContactInfoModal/ContactInfo.jsx
BEFORE:
```jsx
                                falseValue="N"></UX>
                        </UX>
                        <UX
                            linkWith="electroniccoresspondance"
                            position="top"
                            type="tooltip"
                            tooltipIcon="fa fa-info-circle"
                            labelKey="electroniccoresspondancetooltip"></UX>
                    </UX>
                    <UX type="row">
                        <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                            <UX
```
AFTER (ADA compliant):
```jsx
                                falseValue="N"></UX>
                        </UX>
                        <UX
                            linkWith="electroniccoresspondance"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('electroniccoresspondancelbl') + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="electroniccoresspondancetooltip"></UX>
                    </UX>
                    <UX type="row">
                        <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                            <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/ProtestMonetary/MonetaryProtestAcknowledgement/#index.root.jsx
BEFORE:
```jsx
                            <UX id="protestAcklbl2id" type="para" labelKey="protestAcklbl2"></UX>
                            <UX
                                linkWith="protestAcklbl2id"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('protestAcklbl2') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('printConfirmationTooltiplbl')}
                                labelKey="printConfirmationTooltiplbl">
                            </UX>
                        </UX>
                        <UX type="row">
                            <UX groupAlign="center" type="buttonGroup">
                                <UX
```
AFTER (ADA compliant):
```jsx
                            <UX id="protestAcklbl2id" type="para" labelKey="protestAcklbl2"></UX>
                            <UX
                                linkWith="protestAcklbl2id"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('protestAcklbl2') + ' ' + Util.getLabelValue('tooltip')}
                                labelKey="printConfirmationTooltiplbl">
                            </UX>
                        </UX>
                        <UX type="row">
                            <UX groupAlign="center" type="buttonGroup">
                                <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
BEFORE:
```jsx
                            }}
                            required></UX>
                        <UX
                            linkWith="terminationDate"
                            position="top"
                            type="tooltip"
                            tooltipIcon="fa fa-info-circle"
                            labelKey="terminationdatetooltip"></UX>
                    </UX>
                </UX>
                <UX type="row" className="button-group-right-aligned">
                    <UX groupAlign="right" type="buttonGroup">
```
AFTER (ADA compliant):
```jsx
                            }}
                            required></UX>
                        <UX
                            linkWith="terminationDate"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('terminationdate') + ' '
                                + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="terminationdatetooltip"></UX>
                    </UX>
                </UX>
                <UX type="row" className="button-group-right-aligned">
                    <UX groupAlign="right" type="buttonGroup">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/UCXandUCFETransactionSearch/#index.root.jsx
BEFORE:
```jsx
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="searchassertivelbl"
                                    ariaLabel={AppContext.model.getValue(
                                        'transactionlbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('searchassertivelbl')}
                                />
                            </UX>
                        </UX>
                        <UX type="para" className="sr-only" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="row" className="ux-row-center">
                            <UX groupAlign="center" type="buttonGroup">
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="searchassertivelbl"
                                    ariaLabel={Util.getLabelValue('ucxucfetransctionlbl') + ' ' + Util.getLabelValue('tooltip')}
                                />
                            </UX>
                        </UX>
                        <UX type="para" className="sr-only" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="row" className="ux-row-center">
                            <UX groupAlign="center" type="buttonGroup">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/DisplayCoverSheet/#index.root.jsx
BEFORE:
```jsx

                        <UX type="row" className="dtmb-content-spacing">
                            <UX type="column">
                                <UX type="para" labelKey="coversheetpara"></UX>
                            </UX>
                        </UX>

                        <UX type="row" className="dtmb-content-spacing">
                            <UX type="column">
                                <UX type="row" >
                                    <UX groupAlign="end" type="buttonGroup">
                                        <DownloadFile
                                            id="view"
                                            labelKey="printbtnlbl"
                                            fileExtension="pdf"
                                            isButton
                                            isPopup
                                            mode="secondary"
                                            className="secondary-button"
                                            showIf={!AppContext.model.getValue('disablePrintBtn')}
```
AFTER (ADA compliant):
```jsx

                        <UX type="row" className="dtmb-content-spacing">
                            <UX type="column">
                                <UX type="para" labelKey="coversheetpara"></UX>
                            </UX>
                        </UX>
                        <p className="sr-only" id="openstabid" aria-hidden="true">{appConstants.openstab} </p>
                        <UX type="row" className="dtmb-content-spacing">
                            <UX type="column">
                                <UX type="row" >
                                    <UX groupAlign="end" type="buttonGroup">
                                        <DownloadFile
                                            id="view"
                                            labelKey="printbtnlbl"
                                            ariaDescribedby="openstabid"
                                            fileExtension="pdf"
                                            isButton
                                            isPopup
                                            mode="secondary"
                                            className="secondary-button"
                                            showIf={!AppContext.model.getValue('disablePrintBtn')}
```

---

## ADA FIX (buttonGroup) from app/src/Pages/ViewAndMaintain/TRA/PetitionSearch/#index.root.jsx
BEFORE:
```jsx
                                    <UX
                                        linkWith="contains"
                                        position="top"
                                        type="tooltip"
                                        tooltipIcon="fa fa-info-circle mt-1"
                                        labelKey="containsTooltip"
                                        ariaLabel={AppContext.model.getValue('containslbl') + ' ' + AppContext.model.getValue('tooltiplbl') + ' ' + AppContext.model.getValue('containsTooltiplbl')}></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="button-group-right-aligned button-group-equal-width">
                            <UX groupAlign="right" type="buttonGroup">
                                <UX
```
AFTER (ADA compliant):
```jsx
                                    <UX
                                        linkWith="contains"
                                        position="top"
                                        type="tooltip"
                                        tooltipIcon="fa fa-info-circle mt-1"
                                        labelKey="containsTooltip"
                                        ariaLabel={AppContext.model.getValue('containslbl') + ' ' + AppContext.model.getValue('tooltiplbl')}></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="button-group-right-aligned button-group-equal-width">
                            <UX groupAlign="right" type="buttonGroup">
                                <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Claims/ViewAndMaintain/TRA/AddTAAPetition/#index.root.jsx
BEFORE:
```jsx
                        vertical-align="false">
                        <UX
                            labelKey="stateemp"
                            id="stateemployer"
                            type="radioButton"
                            value="Y"
                            ariaLabelText={Util.getLabelValue('stateemparia')}
                        />
                        <UX
                            labelKey="nonstateemp"
                            id="nonstateemployer"
                            type="radioButton"
                            value="N"
                            ariaLabelText={Util.getLabelValue('nonstateemparia')}
                        />
                    </UX>
                    <UX type="row">
                        <UX type="column" className="pl-2">
                            <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                                <UX
```
AFTER (ADA compliant):
```jsx
                        vertical-align="false">
                        <UX
                            labelKey="stateemp"
                            id="stateemployer"
                            type="radioButton"
                            value="Y"
                            ariaLabelText={Util.getLabelValue('stateemp')}
                        />
                        <UX
                            labelKey="nonstateemp"
                            id="nonstateemployer"
                            type="radioButton"
                            value="N"
                            ariaLabelText={Util.getLabelValue('nonstateemp')}
                        />
                    </UX>
                    <UX type="row">
                        <UX type="column" className="pl-2">
                            <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                                <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Claims/ViewAndMaintain/TRA/PetitionSearch/#index.root.jsx
BEFORE:
```jsx
                                    <UX
                                        linkWith="contains"
                                        position="top"
                                        type="tooltip"
                                        tooltipIcon="fa fa-info-circle mt-1"
                                        labelKey="containsTooltip"
                                        arialabel={Util.getLabelValue('containsTooltip')}></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="button-group-right-aligned button-group-equal-width">
                            <UX groupAlign="right" type="buttonGroup">
                                <UX
```
AFTER (ADA compliant):
```jsx
                                    <UX
                                        linkWith="contains"
                                        position="top"
                                        type="tooltip"
                                        tooltipIcon="fa fa-info-circle mt-1"
                                        labelKey="containsTooltip"
                                        ariaLabel={Util.getLabelValue('contains') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('containsTooltip')}></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="button-group-right-aligned button-group-equal-width">
                            <UX groupAlign="right" type="buttonGroup">
                                <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Search/TransactionSearch/#index.root.jsx
BEFORE:
```jsx
                                    labelSubstituteText={labelErrors.translate('cwctransctionlbl')}></UX>
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="searchassertivelbl"
                                />
                            </UX>
                            <UX type="lineBreak"></UX>
                            <UX type="row" className="ux-row-center">
                                <UX groupAlign="center" type="buttonGroup">
```
AFTER (ADA compliant):
```jsx
                                    labelSubstituteText={labelErrors.translate('cwctransctionlbl')}></UX>
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    ariaLabel={AppContext.model.getValue(
                                        'transactionlbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('searchassertivelbl')}
                                    labelKey="searchassertivelbl"
                                />
                            </UX>
                            <UX type="lineBreak"></UX>
                            <UX type="row" className="ux-row-center">
                                <UX groupAlign="center" type="buttonGroup">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Search/UCXandUCFETransactionSearch/#index.root.jsx
BEFORE:
```jsx
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="searchassertivelbl"
                                />
                            </UX>
                        </UX>
                        <UX type="para" className="sr-only" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="row" className="ux-row-center">
                            <UX groupAlign="center" type="buttonGroup">
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    linkWith="searchid"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="searchassertivelbl"
                                    ariaLabel={AppContext.model.getValue(
                                        'transactionlbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('searchassertivelbl')}
                                />
                            </UX>
                        </UX>
                        <UX type="para" className="sr-only" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="row" className="ux-row-center">
                            <UX groupAlign="center" type="buttonGroup">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Monetary/ProtestMonetary/MonetaryProtestAcknowledgement/#index.root.jsx
BEFORE:
```jsx
                            <UX id="protestAcklbl2id" type="para" labelKey="protestAcklbl2"></UX>
                            <UX
                                linkWith="protestAcklbl2id"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                labelKey="printConfirmationTooltiplbl">
                            </UX>
                        </UX>
                        <UX type="row">
                            <UX groupAlign="center" type="buttonGroup">
                                <UX
```
AFTER (ADA compliant):
```jsx
                            <UX id="protestAcklbl2id" type="para" labelKey="protestAcklbl2"></UX>
                            <UX
                                linkWith="protestAcklbl2id"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={ Util.getLabelValue('protestAcklbl2') + ' ' + Util.getLabelValue('tooltip') +  ' ' + Util.getLabelValue('printConfirmationTooltiplbl')}
                                labelKey="printConfirmationTooltiplbl">
                            </UX>
                        </UX>
                        <UX type="row">
                            <UX groupAlign="center" type="buttonGroup">
                                <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Claims/ViewAndMaintain/TRA/AddExtenuatingDetails/#index.root.jsx
BEFORE:
```jsx
                            labelSubstituteText={labelErrors.translate('Notes1')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                                AllowAlphanumericForName: 'invalidvalidation',
                            }}
                            model="extenuatingDetailsViewModel.noteText">
                                <span id ="Notes1-error" role ="alert" className="sr-only" aria-live="assertive">{Util.getLabelValue('arialblNotes1')}</span>
                        </UX>
                    </UX>
                </UX>
                <UX type="row">
                    <UX groupAlign="center" type="buttonGroup">
                        <UX
                            type="button"
                            mode="secondary"
                            click={() => {
                                addExtenuatingDetailsPrevious();
                            }}
                            labelKey="previous"></UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                            labelSubstituteText={labelErrors.translate('Notes1')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                                AllowAlphanumericForName: 'invalidvalidation',
                            }}
                            model="extenuatingDetailsViewModel.noteText">
                            <span id="Notes1-error" role="alert" className="sr-only" aria-live="assertive">{Util.getLabelValue('arialblNotes1')}</span>
                        </UX>
                    </UX>
                </UX>
                <UX type="row">
                    <UX groupAlign="center" type="buttonGroup">
                        <UX
                            type="button"
                            readOnly={false}
                            mode="secondary"
                            click={() => {
                                addExtenuatingDetailsPrevious();
                            }}
                            labelKey="previous"></UX>
                        <UX
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Claims/ActivateNationalEmergency/ActivateExtnPua/#index.root.jsx
BEFORE:
```jsx
                        <UX groupAlign="right" type="buttonGroup">
                            <UX
                                type="button"
                                mode="secondary"
                                className="secondary-button"
                                labelKey="Previous"
                                click={() => {
                                    onPrevious();
                                }}></UX>
                            <UX
                                type="button"
                                mode="primary"
                                className="primary-button"
                                labelKey="nextlbl"
                                click={() => {
                                    onNext();
                                }}></UX>
                        </UX>
                    </UX>
                </UX>
```
AFTER (ADA compliant):
```jsx
                        <UX groupAlign="right" type="buttonGroup">
                            <UX
                                type="button"
                                mode="secondary"
                                className="secondary-button"
                                labelKey="Previous"
                                ariaLabel="Previous"
                                click={() => {
                                    onPrevious();
                                }}></UX>
                            <UX
                                type="button"
                                mode="primary"
                                className="primary-button"
                                labelKey="nextlbl"
                                ariaLabel="Next"
                                click={() => {
                                    onNext();
                                }}></UX>
                        </UX>
                    </UX>
                </UX>
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Icon/Workflows/931RequestRequired/#index.root.jsx
BEFORE:
```jsx
                        bordered={false}
                        className="dtmb-table-compliant"
                    />
                </UX>
                <UX type="row" className="dtmb-content-spacing ml-3">
                    <UX type="label" labelKey="validationresponselbl" />
                    <span role="alert"  aria-live="assertive">
                    <UX type="label" labelKey={AppContext.model.getValue('validationMessage')} /> </span>
                </UX>
                <UX type="row" className="dtmb-compliant-checkbox ml-3">
                    <UX type="checkbox" labelKey="created931lbl" model="checkbox1"/>
                </UX>
                <UX type="row" className="dtmb-compliant-checkbox ml-3">
                    <UX type="checkbox" labelKey="createdfccclbl" model="checkbox2"/>
                </UX>
                <UX type="column">
                    <UX type="row">
                        <UX groupAlign="right" type="buttonGroup">
                            <UX type="button" mode="primary" labelKey="submitlbl" click={submit} className="primary-button"></UX>
                        </UX>
```
AFTER (ADA compliant):
```jsx
                        bordered={false}
                        className="dtmb-table-compliant"
                    />
                </UX>
                <UX type="row" className="dtmb-content-spacing ml-3">
                    <UX type="label" labelKey="validationresponselbl" />
                    <span role="alert" aria-live="assertive">
                        <UX type="label" labelKey={AppContext.model.getValue('validationMessage')} /> </span>
                </UX>
                <UX type="row" className="dtmb-compliant-checkbox ml-3">
                    <UX type="checkbox" labelKey="created931lbl" model="checkbox1" />
                </UX>
                <UX type="row" className="dtmb-compliant-checkbox ml-3">
                    <UX type="checkbox" labelKey="createdfccclbl" model="checkbox2" />
                </UX>
                <UX type="column">
                    <UX type="row">
                        <UX groupAlign="right" type="buttonGroup">
                            <UX type="button" mode="primary" labelKey="submitlbl" click={submit} className="primary-button"></UX>
                        </UX>
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Claims/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                    <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                        <UX
                            type="button"
                            mode="secondary"
                            labelKey="resetbtn"
                            className="secondary-button"
                            click={() => {
                                reset();
                            }}
                            ariadescribedby="resetannoucmenetid"></UX>
                        <UX type="para" className="sr-only" aria-hidden="true" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="button" disabled={AppContext.model.getValue('enable')} mode="primary" className="primary-button" labelKey="submitbtn" click={submit}></UX>
                    </UX>
                </UX>
                <UX type="lineBreak"></UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center dtmb-content-spacing">
                    <UX type="column">
```
AFTER (ADA compliant):
```jsx
                    <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                        <UX
                            type="button"
                            mode="secondary"
                            labelKey="resetbtn"
                            className="secondary-button"
                            arialabel={ Util.getLabelValue('resetbtn') + ' ' + Util.getLabelValue('generatesamplelbl')}
                            click={() => {
                                reset(true);
                            }}></UX>
                        <UX type="button" disabled={AppContext.model.getValue('enable')} mode="primary" className="primary-button" labelKey="submitbtn" click={submit}></UX>
                    </UX>
                </UX>
                <UX type="lineBreak"></UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center dtmb-content-spacing">
                    <UX type="column">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Correspondence/ManageCorrespondence/#index.root.jsx
BEFORE:
```jsx
                            <UX type="row" className="checkBoxTextAlign">
                                <UX
                                    id="checkbox"
                                    type="checkbox"
                                    model="Corrsearch.isContains"
                                    labelKey="containslbl"
                                    ariaLabelText="Contains"
                                    trueValue="true"
                                    falseValue="false"
                                ></UX>
                            </UX>
                            <UX type="row" className="form-row">
                                <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
```
AFTER (ADA compliant):
```jsx
                            <UX type="row" className="checkBoxTextAlign">
                                <UX
                                    id="checkbox"
                                    type="checkbox"
                                    model="Corrsearch.isContains"
                                    labelKey="containslbl"
                                    ariaLabelText="checkboxContains"
                                    trueValue="true"
                                    falseValue="false"
                                ></UX>
                            </UX>
                            <UX type="row" className="form-row">
                                <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/NonMonetary/Appeal/AppealWithDraw/#index.root.jsx
BEFORE:
```jsx
                                        labelKey="withdrawalacceptancevalidate"></UX>
                                </UX>
                            </UX>
                        </UX>

                        <UX type="row">
                        <p class="sr-only" id="nxtid" aria-hidden="true">{Util.getLabelValue('opensadialog')}</p>
                            <UX type="buttonGroup" className="button-group-right-aligned">
                                <UX
                                    type="button" readOnly={false}
                                    mode="secondary"
                                    className="secondary-button"
                                    click={previousPage}
```
AFTER (ADA compliant):
```jsx
                                        labelKey="withdrawalacceptancevalidate"></UX>
                                </UX>
                            </UX>
                        </UX>

                        <UX type="row">
                            <p class="sr-only" id="nxtid" aria-hidden="true">{Util.getLabelValue('opensadialog')}</p>
                            <UX type="buttonGroup" className="button-group-right-aligned">
                                <UX
                                    type="button" readOnly={false}
                                    mode="secondary"
                                    className="secondary-button"
                                    click={previousPage}
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Claims/BTQ/BTQDatacollectioninstruments/#index.root.jsx
BEFORE:
```jsx
                            errormessages={{
                                required: 'btq_DCI_dropdown_mandatory_validation',
                            }}
                            labelSubstituteText={labelErrors.translate('dcilbl')}></UX>
                    </UX>
                </UX>
                <UX type="row" className="col-sm-12">
                    <UX type="column" className="col-sm-12">
                        <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                            <UX
                                type="button" readOnly={false}
                                className="secondary-button"
```
AFTER (ADA compliant):
```jsx
                            errormessages={{
                                required: 'btq_DCI_dropdown_mandatory_validation',
                            }}
                            labelSubstituteText={labelErrors.translate('dcilbl')}></UX>
                    </UX>
                </UX>
                <p className="sr-only" id="openstabid" aria-hidden="true">{appConstants.openstab} </p>
                <UX type="row" className="col-sm-12">
                    <UX type="column" className="col-sm-12">
                        <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                            <UX
                                type="button" readOnly={false}
                                className="secondary-button"
```

---

## ADA FIX (buttonGroup) from app/src/Pages/Benefits/Claims/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                        </UX>
                    ) : (
                        <UX type="section" sectionType="span" className="px-1">
                            <UX type="para" labelKey="nofilechosenlbl"></UX>
                        </UX>
                    )}
                    <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                        <UX
                            type="button"
                            mode="secondary"
                            className="secondary-button"
                            labelKey="clearbtn"
                            click={() => {
                                resetFile();
                            }}></UX>
                        <UX
                            type="button"
                            mode="primary"
                            className="primary-button"
                            labelKey="uploadbtn"
```
AFTER (ADA compliant):
```jsx
                        </UX>
                    ) : (
                        <UX type="section" sectionType="span" className="px-1">
                            <UX type="para" labelKey="nofilechosenlbl"></UX>
                        </UX>
                    )}
                    <div
  id="clearbutton"
  aria-live="polite"
  className="visually-hidden"
></div>
                    <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                        <UX
                            type="button"
                            mode="secondary"
                            className="secondary-button"
                            labelKey="clearbtn"
                            click={() => {
                                clearFile();
                            }}></UX>
                        <UX
                            type="button"
                            mode="primary"
                            className="primary-button"
                            labelKey="uploadbtn"
```