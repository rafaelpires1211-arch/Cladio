import React from 'react';
import { useCurrentFrame, useVideoConfig, interpolate, spring } from 'remotion';

const CachorroCorrend: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames, width, height } = useVideoConfig();

  // Corpo do cachorro se move da esquerda para a direita
  const x = interpolate(frame, [0, durationInFrames], [-180, width + 50]);

  // Salto suave do corpo
  const bounce = Math.sin(frame * 0.4) * 10;
  const y = height / 2 - 60 + bounce;

  // Rotação das patas (ciclo de corrida)
  const pataFrente1 = Math.sin(frame * 0.4) * 35;
  const pataTras1  = Math.sin(frame * 0.4 + Math.PI) * 35;
  const pataFrente2 = Math.sin(frame * 0.4 + Math.PI) * 35;
  const pataTras2  = Math.sin(frame * 0.4) * 35;

  // Balanço do rabo
  const rabo = Math.sin(frame * 0.6) * 25;

  // Balanço das orelhas
  const orelha = Math.sin(frame * 0.4) * 8;

  // Nuvens se movendo
  const nuvem1X = ((width - (frame * 1.2)) % (width + 300)) - 150;
  const nuvem2X = ((width - (frame * 0.8) + 400) % (width + 300)) - 150;

  // Chão se movendo (efeito parallax)
  const chaoOffset = (frame * 4) % 120;

  return (
    <div style={{ width, height, position: 'relative', overflow: 'hidden', background: 'linear-gradient(to bottom, #87CEEB 0%, #b0e0f0 60%, #90EE90 60%, #5a9e5a 100%)' }}>

      {/* Sol */}
      <div style={{ position: 'absolute', top: 40, right: 100, width: 80, height: 80, borderRadius: '50%', background: '#FFD700', boxShadow: '0 0 40px #FFD700' }} />

      {/* Nuvens */}
      <Nuvem x={nuvem1X} y={60} escala={1} />
      <Nuvem x={nuvem2X} y={100} escala={0.75} />

      {/* Chão com listras (efeito movimento) */}
      <svg style={{ position: 'absolute', bottom: 0, left: 0 }} width={width} height={60}>
        {Array.from({ length: 20 }).map((_, i) => (
          <rect
            key={i}
            x={i * 120 - chaoOffset}
            y={20}
            width={60}
            height={40}
            fill="#4a8a4a"
            opacity={0.4}
          />
        ))}
      </svg>

      {/* Cachorro */}
      <svg
        style={{ position: 'absolute', left: x, top: y }}
        width={160}
        height={120}
        viewBox="0 0 160 120"
      >
        {/* Rabo */}
        <g transform={`translate(10, 50) rotate(${rabo}, 0, 0)`}>
          <ellipse cx={-10} cy={0} rx={30} ry={9} fill="#C8A46E" transform="rotate(-20)" />
        </g>

        {/* Patas traseiras */}
        <g transform="translate(30, 80)">
          <rect
            x={-6} y={0} width={12} height={35}
            rx={6}
            fill="#C8A46E"
            transform={`rotate(${pataTras1}, 0, 0)`}
          />
          <rect
            x={8} y={0} width={12} height={35}
            rx={6}
            fill="#B8946E"
            transform={`rotate(${pataTras2}, 10, 0)`}
          />
        </g>

        {/* Corpo */}
        <ellipse cx={70} cy={60} rx={55} ry={32} fill="#D4A96A" />

        {/* Manchas do corpo */}
        <ellipse cx={60} cy={52} rx={18} ry={12} fill="#A0622A" opacity={0.4} />
        <ellipse cx={90} cy={68} rx={14} ry={9} fill="#A0622A" opacity={0.3} />

        {/* Patas dianteiras */}
        <g transform="translate(100, 80)">
          <rect
            x={-6} y={0} width={12} height={35}
            rx={6}
            fill="#C8A46E"
            transform={`rotate(${pataFrente1}, 0, 0)`}
          />
          <rect
            x={8} y={0} width={12} height={35}
            rx={6}
            fill="#B8946E"
            transform={`rotate(${pataFrente2}, 10, 0)`}
          />
        </g>

        {/* Pescoço */}
        <ellipse cx={118} cy={52} rx={18} ry={16} fill="#D4A96A" />

        {/* Cabeça */}
        <circle cx={130} cy={35} r={26} fill="#D4A96A" />

        {/* Orelha */}
        <ellipse
          cx={118} cy={18}
          rx={10} ry={16}
          fill="#A0622A"
          transform={`rotate(${orelha}, 118, 18)`}
        />

        {/* Focinho */}
        <ellipse cx={148} cy={40} rx={14} ry={10} fill="#C49060" />

        {/* Nariz */}
        <ellipse cx={156} cy={37} rx={5} ry={4} fill="#333" />

        {/* Olho */}
        <circle cx={138} cy={30} r={5} fill="#333" />
        <circle cx={139} cy={29} r={1.5} fill="white" />

        {/* Boca */}
        <path d="M 148 44 Q 154 49 160 44" stroke="#A0622A" strokeWidth={2} fill="none" />

        {/* Língua */}
        <ellipse cx={155} cy={48} rx={5} ry={7} fill="#FF6B8A" />
      </svg>

      {/* Partículas de poeira */}
      {[0, 1, 2].map((i) => {
        const pX = x - 20 - i * 18;
        const pY = y + 95 + Math.sin(frame * 0.5 + i) * 5;
        const opacity = interpolate(
          (frame + i * 8) % 24,
          [0, 12, 24],
          [0.6, 0.2, 0]
        );
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: pX,
              top: pY,
              width: 14 - i * 3,
              height: 14 - i * 3,
              borderRadius: '50%',
              background: '#D4A96A',
              opacity,
            }}
          />
        );
      })}

      {/* Título */}
      <div style={{
        position: 'absolute',
        bottom: 24,
        width: '100%',
        textAlign: 'center',
        fontFamily: 'sans-serif',
        fontSize: 28,
        fontWeight: 'bold',
        color: '#fff',
        textShadow: '2px 2px 6px rgba(0,0,0,0.5)',
      }}>
        🐾 Cachorro Correndo!
      </div>
    </div>
  );
};

const Nuvem: React.FC<{ x: number; y: number; escala: number }> = ({ x, y, escala }) => (
  <div style={{ position: 'absolute', left: x, top: y, transform: `scale(${escala})`, transformOrigin: 'top left' }}>
    <div style={{ position: 'relative', width: 120, height: 60 }}>
      <div style={{ position: 'absolute', bottom: 0, left: 10, width: 100, height: 40, borderRadius: 20, background: 'rgba(255,255,255,0.9)' }} />
      <div style={{ position: 'absolute', bottom: 20, left: 20, width: 60, height: 50, borderRadius: '50%', background: 'rgba(255,255,255,0.9)' }} />
      <div style={{ position: 'absolute', bottom: 20, left: 50, width: 50, height: 40, borderRadius: '50%', background: 'rgba(255,255,255,0.9)' }} />
    </div>
  </div>
);

export default CachorroCorrend;
