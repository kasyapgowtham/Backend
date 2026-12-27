import React from "react";
import { UX } from "lift-react";

export default function TestPage() {
  return (
    <UX type="page">
      <UX type="row">
        <UX
          id="endDate"
          type="date"
          labelKey="endDateLbl"
          model="form.endDate"
          required
          errormessages={{ required: "common_mandatory_validation" }}
          aria-describedby="endDate-error"
          labelSubstituteText={LabelErrors.translate('endDateLbl')}
        />
        <UX
          id="deleteButton"
          type="button"
          symbol="far fa-trash-alt"
          className="icon-primary cursor-pointer deletebutton"
          useAriaTag="true"
          tabIndex="0"
          ariaLabel={Util.getLabelValue('delete')}
          click={() => onDelete()}
        />
      </UX>
    </UX>
  );
}
