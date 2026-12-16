import { Modal } from "./modals";
import Button from "./buttons";
import { useT } from "../utils/hooks/useT";

// El servidor ya guardó la partida cuando envía "time_up": aquí solo se muestra el resultado.
export default function TimesUpModal({ open, solved, onHome }) {
  const { t } = useT();
  const text = t.game.timesUp;

  return (
    <Modal
      open={open}
      onClose={onHome}
      title={text.title}
      footer={<Button text={text.home} onClick={onHome} type="warning" />}
    >
      <p className="mb-3 text-sm">
        {text.intro}{" "}
        <span className="font-display text-lg font-bold text-cp-green">{solved}</span>{" "}
        {text.unit(solved)}. {text.saved}
      </p>
    </Modal>
  );
}
